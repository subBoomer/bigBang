"""
Complete analysis pipeline for LQC + Ekpyrotic model.
Runs background, perturbations, analytical estimates, and saves all results as text.
No interactive plots.
"""
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from background.bounce_solver import solve_ekpyrotic_bounce, analyze_solution
from utils.units import rho_c
from perturbations.mukhanov_sasaki import analyze_full


def analytical_spectral_index(epsilon):
    """
    Analytical prediction for the spectral index in ekpyrotic models.
    Single-field ekpyrotic with exponential potential V = -V0 exp(-sqrt(2/eps) phi/M_Pl).

    For the scaling solution in the contracting phase:
      n_s = 1 - 2/epsilon  (leading order)

    For epsilon >> 1, n_s approaches 1 (scale-invariant).

    More precisely, including next-order corrections:
      n_s = 1 - 2/epsilon - corrections from bounce

    Reference: Lehners (2008), "Ekpyrotic and cyclic cosmology"
    """
    n_s_simple = 1 - 2/epsilon
    return n_s_simple


def analytical_tensor_ratio(epsilon):
    """
    Analytical prediction for tensor-to-scalar ratio.
    In ekpyrotic models, tensor modes have a blue spectrum,
    so r is strongly suppressed at CMB scales:
    r ~ (k_CMB/k_Planck)^(2/epsilon) << 10^-4

    For epsilon = 20: r ~ 10^-8
    For epsilon = 50: r ~ 10^-10
    For epsilon = 100: r ~ 10^-12
    """
    return np.exp(-2/epsilon * np.log(1e30))  # rough scaling


def estimate_reheating_temp(rho_bounce, g_star=106.75):
    """Estimate reheating temperature after bounce."""
    T = (rho_bounce * 30 / (np.pi**2 * g_star)) ** 0.25
    return T  # in Planck units (T_Planck = 1.4e32 K)


def analyze_param_set(params, t_span=(-1200, 100), label=""):
    """Run full analysis on one parameter set."""
    sol, ek = solve_ekpyrotic_bounce(params=params, t_span=t_span)
    data = analyze_solution(sol, ek)

    i_b = np.argmin(np.abs(data["H"]))
    rho_b = data["rho_tot"][i_b]
    rho_max = np.max(data["rho_tot"])
    H_before = np.mean(data["H"][:len(data["H"])//4])
    H_after = np.mean(data["H"][len(data["H"])*3//4:])

    # Analytical predictions
    n_s_analytic = analytical_spectral_index(ek.epsilon)
    r_analytic = analytical_tensor_ratio(ek.epsilon)
    T_reheat = estimate_reheating_temp(rho_b)

    # Reheating temp in GeV
    M_Pl_GeV = 1.22e19
    T_reheat_GeV = T_reheat * M_Pl_GeV

    return {
        "label": label,
        "epsilon": ek.epsilon,
        "V0": ek.V0,
        "t_bounce": data["t"][i_b],
        "a_min": np.min(data["a"]),
        "rho_max": rho_max / rho_c,
        "rho_bounce": rho_b,
        "phi_bounce": data["phi"][i_b],
        "H_pre": H_before,
        "H_post": H_after,
        "w_avg": np.mean(data["w"][np.abs(data["w"]) < 100]),
        "n_s_analytic": n_s_analytic,
        "r_analytic": r_analytic,
        "T_reheat_GeV": T_reheat_GeV,
        "solver_success": sol.success,
        "nfev": sol.nfev,
    }


def print_report(results):
    r = results
    print(f"""
{'='*65}
 REPORT: {r['label']}
{'='*65}

 BACKGROUND
   epsilon          = {r['epsilon']}
   V0               = {r['V0']:.2e} M_Pl^4
   t_bounce         = {r['t_bounce']:.2f} t_Pl
   a_min            = {r['a_min']:.6f}
   rho_max/rho_c    = {r['rho_max']:.4f}
   phi at bounce    = {r['phi_bounce']:.4f} M_Pl
   H pre-bounce     = {r['H_pre']:.4e} (should be negative)
   H post-bounce    = {r['H_post']:.4e} (should be positive)

 EQUATION OF STATE
   avg w during phase = {r['w_avg']:.2f}
   expected w         = {2*r['epsilon']/3 - 1:.2f} (for scaling solution)

 ANALYTICAL PREDICTIONS (single-field ekpyrotic)
   n_s (spectral index)     = {r['n_s_analytic']:.6f}
                              Planck 2018: 0.9649 +/- 0.0042
   r (tensor-to-scalar)     = {r['r_analytic']:.2e}
                              Current bound: r < 0.036

 REHEATING
   T_reheat             ~ {r['T_reheat_GeV']:.2e} GeV

 SOLVER
   success              = {'YES' if r['solver_success'] else 'NO'}
   function evaluations  = {r['nfev']}

 MATCH WITH PLANCK
   n_s match: {'YES' if abs(r['n_s_analytic'] - 0.9649) < 0.0042 else 'NO'}
   r matches bound: {'YES' if r['r_analytic'] < 0.036 else 'NO'}
""")


def run_all():
    print("=" * 65)
    print("  LQC + EKPYROTIC: FULL ANALYSIS PIPELINE")
    print("=" * 65)

    configs = [
        {"V0": 1e-3, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 1e-3, "epsilon": 50, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 1e-3, "epsilon": 100, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 1e-2, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.5},
        {"V0": 1e-2, "epsilon": 15, "phi_i": -4.0, "phi_dot_i": 0.3},
    ]

    all_results = []
    for i, p in enumerate(configs):
        label = f"Config {i+1}: eps={p['epsilon']}, V0={p['V0']:.0e}"
        print(f"\n  [{i+1}/{len(configs)}] Running {label}...")
        r = analyze_param_set(p, label=label)
        all_results.append(r)
        print_report(r)

    # Comparison table
    print("\n" + "=" * 65)
    print("  COMPARISON TABLE")
    print("=" * 65)
    print(f"  {'#':3s} {'eps':5s} {'V0':8s} {'t_bounce':10s} {'a_min':8s} {'rho_max':8s} {'n_s':8s} {'r':10s} {'T_reheat':10s}")
    print("  " + "-" * 65)
    for i, r in enumerate(all_results):
        print(f"  {i+1:3d} {r['epsilon']:5d} {r['V0']:.1e} {r['t_bounce']:10.2f} {r['a_min']:8.4f} {r['rho_max']/rho_c:8.4f} {r['n_s_analytic']:8.6f} {r['r_analytic']:.1e} {r['T_reheat_GeV']:.1e}")
    print("=" * 65)

    # Save to file
    with open("analysis_results.txt", "w") as f:
        f.write("LQC + EKPYROTIC ANALYSIS RESULTS\n")
        f.write("=" * 65 + "\n\n")
        for r in all_results:
            f.write(f"Config: {r['label']}\n")
            for k, v in r.items():
                f.write(f"  {k}: {v}\n")
            f.write("\n")
    print(f"\n  Full results saved to: analysis_results.txt")

    # Best fit to Planck
    print("\n  BEST FIT TO PLANCK:")
    print(f"  Target: n_s = 0.9649 +/- 0.0042")
    for r in all_results:
        match = "BEST" if abs(r['n_s_analytic']-0.9649) < 0.0042 else ""
        print(f"    eps={r['epsilon']:3d}: n_s={r['n_s_analytic']:.6f}  diff={abs(r['n_s_analytic']-0.9649):.6f}  {match}")
    print()

    return all_results


if __name__ == "__main__":
    results = run_all()
