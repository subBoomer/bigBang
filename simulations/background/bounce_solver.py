"""
Full background solver for the LQC + Ekpyrotic bounce model.
Solves the coupled system:
  - Modified Friedmann: H^2 = (kappa/3) rho (1 - rho/rho_c)
  - Field equation: phi_ddot + 3 H phi_dot + dV/dphi = 0
  - Radiation: rho_r_dot + 4 H rho_r = 0
"""
import os
import sys
import numpy as np
from scipy.integrate import solve_ivp

# Add parent to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.units import kappa, rho_c
from background.lqc_friedmann import hubble_squared, raychaudhuri
from background.ekpyrotic_field import EkpyroticPotential


# Default parameters (Planck units)
DEFAULT_PARAMS = {
    "V0": 1e-3,       # Potential amplitude (larger for faster dynamics)
    "epsilon": 20,    # Steepness parameter (>> 1 for ekpyrotic)
    "phi_i": -5.0,    # Initial field value
    "phi_dot_i": 0.1, # Initial field velocity
    "a_i": 1.0,       # Initial scale factor
    "rho_r_i": 0.0,   # Initial radiation density
    "reheating_eff": 1.0,  # Reheating efficiency
}


def system(t, y, ekpyrotic):
    """
    RHS of the ODE system.
    y = [phi, phi_dot, a, rho_r]
    """
    phi, phi_dot, a, rho_r = y

    # Total density and pressure
    rho_phi = ekpyrotic.rho_phi(phi, phi_dot)
    p_phi = ekpyrotic.p_phi(phi, phi_dot)
    rho_tot = rho_phi + rho_r
    p_tot = p_phi + rho_r / 3.0

    # Hubble parameter from constraint
    H_sq = hubble_squared(rho_tot)
    if H_sq < 0:
        H = 0.0  # past the bounce point, H^2 unphysical
    else:
        H = np.sqrt(H_sq)
        # Branch: contracting (H<0) if BEFORE the bounce, expanding (H>0) after
        # Track whether we've passed the bounce via density crossing rho_c
        if rho_tot < rho_c * 0.99 and t < 0:
            H = -np.sqrt(H_sq)
        elif rho_tot >= rho_c * 0.99:
            H = np.sqrt(H_sq)
        elif t >= 0:
            H = np.sqrt(H_sq)
        else:
            H = -np.sqrt(H_sq)

    # Derivatives
    phi_ddot = ekpyrotic.equation_of_motion(phi, phi_dot, H)
    a_dot = H * a
    rho_r_dot = -4.0 * H * rho_r

    return [phi_dot, phi_ddot, a_dot, rho_r_dot]


def bounce_event(t, y, ekpyrotic):
    """
    Event: H = 0 at the bounce.
    """
    phi, phi_dot, a, rho_r = y
    rho_tot = ekpyrotic.rho_phi(phi, phi_dot) + rho_r
    H_sq = hubble_squared(rho_tot)
    if H_sq >= 0:
        return -np.sqrt(H_sq)
    return 0.0

bounce_event.terminal = True
bounce_event.direction = 1


def solve_ekpyrotic_bounce(params=None, t_span=(-1000, 100), dense=True):
    """
    Solve the full LQC + Ekpyrotic background evolution.
    """
    if params is None:
        params = {}

    p = {**DEFAULT_PARAMS, **params}
    ekpyrotic = EkpyroticPotential(p["V0"], p["epsilon"])

    y0 = [p["phi_i"], p["phi_dot_i"], p["a_i"], p["rho_r_i"]]

    sol = solve_ivp(
        system,
        t_span,
        y0,
        method="RK45",
        dense_output=dense,
        args=(ekpyrotic,),
        events=[bounce_event],
        max_step=0.5,
        rtol=1e-8,
        atol=1e-10,
    )

    return sol, ekpyrotic


def analyze_solution(sol, ekpyrotic):
    """Extract key quantities from the solution."""
    t = sol.t
    phi = sol.y[0]
    phi_dot = sol.y[1]
    a = sol.y[2]
    rho_r = sol.y[3]

    rho_phi = np.array([ekpyrotic.rho_phi(phi[i], phi_dot[i]) for i in range(len(t))])
    rho_tot = rho_phi + rho_r

    H_sq = hubble_squared(rho_tot)
    H = np.where(H_sq >= 0, -np.sqrt(H_sq), 0.0)

    # Mark post-bounce points as positive H
    if sol.t_events[0].size > 0:
        t_b = sol.t_events[0][0]
        mask = t > t_b
        H[mask] = np.where(H_sq[mask] >= 0, np.sqrt(H_sq[mask]), 0.0)

    p_phi = np.array([ekpyrotic.p_phi(phi[i], phi_dot[i]) for i in range(len(t))])
    p_tot = p_phi + rho_r / 3.0
    w = np.where(np.abs(rho_tot) > 1e-10, p_tot / (rho_tot + 1e-30), 0.0)

    return {
        "t": t,
        "phi": phi,
        "phi_dot": phi_dot,
        "a": a,
        "rho_phi": rho_phi,
        "rho_r": rho_r,
        "rho_tot": rho_tot,
        "H": H,
        "w": w,
        "H_sq": H_sq,
    }


def print_bounce_parameters(sol, ekpyrotic):
    """Print key parameters of the bounce solution."""
    data = analyze_solution(sol, ekpyrotic)
    i_min = np.argmin(data["a"])
    i_max_rho = np.argmax(data["rho_tot"])

    if sol.t_events[0].size > 0:
        t_bounce = sol.t_events[0][0]
    else:
        t_bounce = data["t"][i_min]

    print("=" * 60)
    print("BOUNCE SOLUTION SUMMARY")
    print("=" * 60)
    print(f"  Ekpyrotic epsilon  : {ekpyrotic.epsilon}")
    print(f"  Ekpyrotic V0       : {ekpyrotic.V0:.2e} M_Pl^4")
    print(f"  Bounce time        : t = {t_bounce:.4f} t_Pl")
    print(f"  Scale factor at min: a_min = {data['a'][i_min]:.6e}")
    print(f"  Max total density  : rho_max = {data['rho_tot'][i_max_rho]:.4f} rho_c")
    print(f"  Critical density   : rho_c = {rho_c:.4f} M_Pl^4")
    print(f"  Field at bounce    : phi_b = {data['phi'][i_min]:.4f} M_Pl")
    print(f"  Solver success     : {sol.success}")
    print(f"  Evaluations        : {sol.nfev}")
    print("=" * 60)
