import numpy as np

# Fundamental constants (natural units: c = hbar = 1)
M_Planck = 1.0  # Reduced Planck mass = 1 in Planck units
M_Pl = 1.0      # Shorthand

# In natural units:
# 1/M_Pl = sqrt(8piG) ~ 8.1e-33 cm
# 1/M_Pl^2 = 8piG ~ 6.7e-66 cm^2

G = 1.0 / (8 * np.pi)  # Newton's constant in Planck units
kappa = 8 * np.pi * G  # = 1.0 in these units

# Critical density for LQC bounce
rho_c = 0.41  # In Planck units (M_Pl^4)

# Physical constants (SI for reference)
G_SI = 6.67430e-11  # m^3 kg^-1 s^-2
c_SI = 299792458     # m/s
hbar_SI = 1.054571817e-34  # J s
M_Pl_SI = 2.176434e-8      # kg (reduced Planck mass)
t_Pl_SI = 5.391247e-44     # s
rho_Pl_SI = 5.16e96        # kg/m^3

def rho_to_SI(rho_planck):
    """Convert Planck-unit density to SI (kg/m^3)"""
    return rho_planck * rho_Pl_SI

def t_to_SI(t_planck):
    """Convert Planck-unit time to seconds"""
    return t_planck * t_Pl_SI

def check_rho_critical(rho):
    """Check if density is near the LQC critical density"""
    return np.abs(rho - rho_c) / rho_c
