import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.units import kappa, rho_c

def hubble_squared(rho):
    """
    LQC-modified Friedmann equation:
    H^2 = (kappa/3) * rho * (1 - rho/rho_c)
    """
    return (kappa / 3.0) * rho * (1.0 - rho / rho_c)


def hubble(rho, contracting=True):
    """
    Hubble parameter from LQC.
    contracting=True for pre-bounce branch (H < 0).
    """
    sign = -1.0 if contracting else 1.0
    return sign * np.sqrt(np.abs(hubble_squared(rho)))


def raychaudhuri(rho, p):
    """
    LQC-modified Raychaudhuri equation.
    Derived from: a_ddot/a = d(H)/dt + H^2
    Using H^2 = (kappa/3)*rho*(1-rho/rho_c) and d(rho)/dt = -3H(rho+p):
    
    a_ddot/a = -(kappa/6)(rho+3p)[1 - 2(rho+3p/2)/rho_c] 
    
    Simplified form valid for all densities below rho_c:
    a_ddot/a = -(kappa/6)(rho+3p) + (kappa/3)(rho/rho_c)(rho+3p)
    """
    gr_term = -(kappa / 6.0) * (rho + 3.0 * p)
    lqc_correction = (kappa / 3.0) * (rho / rho_c) * (rho + 3.0 * p)
    return gr_term + lqc_correction


def critical_density_check(rho):
    """Check how close we are to the bounce."""
    return rho / rho_c


def lqc_correction_factor(rho):
    """
    The quantum correction factor (1 - rho/rho_c).
    = 1 at low densities, → 0 as rho → rho_c.
    """
    return 1.0 - rho / rho_c


def find_bounce(density_array):
    """
    Find the bounce point(s) in an evolution.
    Returns indices where density crosses rho_c.
    """
    crossings = []
    for i in range(1, len(density_array)):
        if (density_array[i-1] - rho_c) * (density_array[i] - rho_c) < 0:
            crossings.append(i)
    return crossings
