import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.units import M_Pl, kappa


class EkpyroticPotential:
    """
    Steep negative exponential potential:
    V(phi) = -V0 * exp(-sqrt(2/epsilon) * phi / M_Pl)

    This drives the slow contraction phase before the bounce.
    """

    def __init__(self, V0, epsilon, M_pl=M_Pl):
        self.V0 = V0
        self.epsilon = epsilon
        self.M_pl = M_pl
        self.coupling = np.sqrt(2.0 / epsilon) / M_pl

    def V(self, phi):
        """Potential energy V(phi)."""
        return -self.V0 * np.exp(-self.coupling * phi)

    def dV_dphi(self, phi):
        """Derivative dV/dphi."""
        return -self.coupling * self.V(phi)

    def d2V_dphi2(self, phi):
        """Second derivative d^2V/dphi^2."""
        return self.coupling**2 * self.V(phi)

    def rho_phi(self, phi, phi_dot):
        """Energy density of the ekpyrotic field."""
        return 0.5 * phi_dot**2 + self.V(phi)

    def p_phi(self, phi, phi_dot):
        """Pressure of the ekpyrotic field."""
        return 0.5 * phi_dot**2 - self.V(phi)

    def w_phi(self, phi, phi_dot, eps=1e-10):
        """Equation of state w = p/rho."""
        rho = self.rho_phi(phi, phi_dot)
        p = self.p_phi(phi, phi_dot)
        return p / (rho + eps)  # avoid division by zero

    def equation_of_motion(self, phi, phi_dot, H):
        """
        Field equation: phi_ddot + 3*H*phi_dot + dV/dphi = 0
        Returns phi_ddot.
        """
        return -3.0 * H * phi_dot - self.dV_dphi(phi)

    def ekpyrotic_scaling_phi(self, t):
        """
        Approximate scaling solution for phi(t) in the contracting phase.
        Only valid during the ekpyrotic attractor phase (t < 0, |t| >> 1).
        """
        if t >= 0:
            return None
        return (1.0 / self.coupling) * np.log(-np.sqrt(self.V0 / self.epsilon) * t)

    def ekpyrotic_scaling_H(self, t):
        """
        Approximate H(t) during the ekpyrotic scaling phase.
        H = 1/(epsilon * t) for t < 0.
        """
        if t >= 0:
            return None
        return 1.0 / (self.epsilon * t)
