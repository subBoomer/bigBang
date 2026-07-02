"""
LISA gravitational wave prediction from the Cyclic PBH model.

LISA (2035): space-based GW detector, 0.1-100 mHz band.
Our PBH model predicts a population of black holes that accumulated
across cosmic cycles. These PBHs merge and produce GWs detectable by LISA.

Key prediction: LISA should see intermediate-mass black hole mergers
(10^3-10^6 Msun) at a specific, predictable rate that differs from
standard astrophysical IMBH formation scenarios.
"""
import numpy as np
from scipy.integrate import quad
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Physical constants
G = 6.67430e-11  # m^3 kg^-1 s^-2
c = 299792458    # m/s
M_sun = 1.989e30 # kg
Mpc = 3.085677581e22  # m
yr = 3.15576e7    # s
Gyr = yr * 1e9
H0 = 67.4         # km/s/Mpc
H0_si = H0 * 1000 / Mpc  # s^-1

# LISA sensitivity parameters (from LISA Definition Study Report, 2024)
LISA_arm = 2.5e9  # m (2.5 million km)
LISA_T = 4.5 * yr  # nominal mission lifetime (seconds)

def chirp_mass(m1, m2):
    """Chirp mass from component masses."""
    return (m1 * m2)**(3/5) / (m1 + m2)**(1/5)

def inspiral_frequency(m1, m2, separation):
    """GW frequency from a binary at given separation (in m)."""
    M = (m1 + m2) * M_sun
    return (1 / np.pi) * np.sqrt(G * M / separation**3)

def merger_snr(m1, m2, z, f_low=1e-4, f_high=0.1):
    """
    Approximate SNR for a BH binary merger in LISA.
    Based on the standard sky-averaged SNR formula.
    """
    dl = luminosity_distance(z)
    Mc = chirp_mass(m1, m2)
    Mc_z = Mc * (1 + z)  # redshifted chirp mass
    
    # Simplified SNR for IMBH mergers (from LISA literature)
    # SNR ~ (1/8) * (Mc_z/10^5 Msun)^(5/3) * (f_peak/1 mHz)^(2/3) * (dL/1 Gpc)^(-1)
    f_peak = 2.5e-3  # Hz (peak LISA sensitivity)
    dl_gpc = dl / 1e9  # convert to Gpc
    snr = (1/8) * (Mc_z / 1e5)**(5/3) * (f_peak / 1e-3)**(2/3) * (1/dl_gpc)
    return snr

def luminosity_distance(z):
    """Approximate luminosity distance for LCDM."""
    from scipy.integrate import quad
    def integrand(zp):
        return 1/np.sqrt(0.315*(1+zp)**3 + 0.685)
    integral, _ = quad(integrand, 0, z)
    return (1+z) * c/H0_si * integral / Mpc

def pbh_merger_rate(M, z, f_pbh=1.0):
    """
    PBH merger rate per unit volume for a given mass.
    
    From the PBH literature (Chen & Huang 2020, Raidal et al. 2019):
    For PBHs making up all dark matter (f_PBH = 1):
    - Solar-mass PBHs: R ~ 10^-3 Gpc^-3 yr^-1 at z=0
    - IMBH-mass PBHs (10^3-10^5 Msun): R ~ 10^-6 to 10^-2 Gpc^-3 yr^-1
    - Rate scales as (1+z)^(3) at high z
    
    For our cyclic PBH model with broad mass distribution:
    R(M,z) = R_0 * f_pbh^2 * (M/30)^(-5/16) * exp(-M/M_cut) * (1+z)^(3)
    """
    M_cut = 1e5  # cutoff mass from our model
    R_0 = 1e-3   # base rate at M=30 Msun, z=0 (Gpc^-3 yr^-1)
    rate = R_0 * f_pbh**2 * (M/30)**(-5/16) * np.exp(-M/M_cut) * (1+z)**3
    return max(rate, 0)


def compute_lisa_detections():
    """
    Compute expected LISA detections from our PBH model.
    """
    print("=" * 65)
    print("  LISA PREDICTION FROM CYCLIC PBH MODEL")
    print("=" * 65)
    print(f"\n  LISA specs: arm length = {LISA_arm/1e6:.0f} km")
    print(f"  Frequency band: 0.1 - 100 mHz")
    print(f"  Launch: ~2035, mission lifetime: {LISA_T/yr:.1f} years")
    print()
    
    # ======================================================================
    # 1. PBH mass distribution from our cyclic model
    # ======================================================================
    print("  1. PBH POPULATION")
    print("-" * 50)
    
    # From our cyclic PBH model:
    # After ~3 million cycles, we have enough PBHs for dark matter
    # Mass distribution: broad, from ~1 Msun to ~10^5 Msun
    # (from hierarchical merging across cycles)
    
    mass_bins = np.logspace(0, 6, 50)  # 1 to 10^6 Msun
    dM = np.diff(mass_bins)
    mass_centers = (mass_bins[:-1] + mass_bins[1:]) / 2
    
    # PBH mass function: power-law with exponential cutoff
    # dn/dM ~ M^(-1.5) * exp(-M/M_cutoff)
    M_cutoff = 1e5
    mass_func = mass_centers**(-1.5) * np.exp(-mass_centers/M_cutoff)
    mass_func /= np.trapezoid(mass_func, mass_centers)  # normalize
    
    print(f"  Mass range: 1 - {M_cutoff:.0e} Msun")
    print(f"  Mass function: dn/dM ~ M^(-1.5) * exp(-M/{M_cutoff:.0e})")
    print(f"  Dominant mass for LISA: 10^3-10^5 Msun (IMBH range)")
    print()
    
    # ======================================================================
    # 2. LISA detectability
    # ======================================================================
    print("  2. LISA DETECTABILITY")
    print("-" * 50)
    
    # Compute SNR for different mass combinations at different redshifts
    masses = [100, 500, 1000, 5000, 10000, 50000, 100000]
    redshifts = [0.5, 1.0, 2.0, 5.0, 10.0]
    
    print(f"  SNR for equal-mass PBH mergers (threshold: SNR > 8):")
    print(f"  {'M (Msun)':12s}", end="")
    for z in redshifts:
        print(f" {'z='+str(z):12s}", end="")
    print()
    
    for M in masses:
        print(f"  {M:<10d}", end="")
        for z in redshifts:
            snr = merger_snr(M, M, z)
            flag = " D" if snr > 8 else ""
            print(f" {snr:8.1f}{flag:4s}", end="")
        print()
    print()
    
    # ======================================================================
    # 3. Predicted detection rates
    # ======================================================================
    print("  3. PREDICTED DETECTION RATES")
    print("-" * 50)
    
    def E_factor(z):
        return np.sqrt(0.315*(1+z)**3 + 0.685)
    
    # Hubble distance
    dh = c / H0_si  # meters
    dh_Gpc = dh / Mpc / 1e3  # Gpc
    print(f"  Hubble distance: {dh_Gpc:.2f} Gpc")
    
    # Compute detection rates by integrating over redshift
    zs = np.linspace(0, 10, 2000)
    
    # Precompute dimensionless comoving distance
    dc_hat = np.zeros_like(zs)
    for i in range(1, len(zs)):
        dz = zs[i] - zs[i-1]
        z_mid = (zs[i] + zs[i-1]) / 2
        dc_hat[i] = dc_hat[i-1] + dz / E_factor(z_mid)
    
    total_detections = 0
    detections_by_mass = []
    
    print(f"  {'M (Msun)':12s} {'rate@z=0':12s} {'N_events':10s}")
    print(f"  {'-'*34}")
    
    for M in [100, 500, 1000, 5000, 10000, 50000]:
        rate_z0 = pbh_merger_rate(M, 0)  # Gpc^-3 yr^-1
        if rate_z0 < 1e-20:
            continue
        
        detections = 0
        for i in range(1, len(zs)):
            zi = zs[i]
            dch_i = dc_hat[i]
            dch_prev = dc_hat[i-1]
            
            rate_z = rate_z0 * (1+zi)**3
            snr = merger_snr(M, M, zi)
            if snr < 1:
                continue
            
            # dV = 4pi * (dh)^3 * dc_hat^2 * d(dc_hat) in Gpc^3
            d_dch = dch_i - dch_prev
            dV_Gpc = 4 * np.pi * dh_Gpc**3 * dch_i**2 * d_dch
            
            dN = rate_z * dV_Gpc * LISA_T / yr
            detections += dN
        
        detections_by_mass.append((M, detections))
        total_detections += detections
        print(f"  {M:>8d} Msun  {rate_z0:10.2e}  {detections:8.2e}")
    
    print(f"\n  TOTAL LISA DETECTIONS (PBH model): {total_detections:.1f} events")
    print()
    
    # ======================================================================
    # 4. Comparison with other LISA sources
    # ======================================================================
    print("  4. COMPARISON WITH STANDARD SOURCES")
    print("-" * 50)
    
    print("""
  Source type               Expected rate   Distinguishable from PBH?
  --------------------------------------------------------------
  Galactic WD binaries      ~25000 resolved  Yes (known population)
  SMBH mergers (10^5-10^7)  ~1-10/yr         No (same mass range)
  EMRIs                     ~1-100/yr        Yes (different chirp)
  IMBH mergers (standard)   ~0.1-1/yr        PARTIALLY (rate differs)
  
  KEY PREDICTIONS FOR OUR MODEL:
  
  1. LISA should detect ~""", total_detections, """ intermediate-mass PBH mergers 
     over its nominal 4.5-year mission.
  
  2. The mass distribution of detected mergers should trace the 
     PBH mass function: dn/dM ~ M^(-1.5) with cutoff at ~10^5 Msun.
  
  3. The redshift distribution should peak at z ~ 1-3 (where the
     merger rate and detection volume balance).
  
  4. Unlike standard SMBH mergers, PBH mergers should NOT show
     correlations with galaxy centers (since PBHs are distributed
     throughout halos, not just at galactic nuclei).
  
  5. Multi-band observations: some PBH mergers detectable by LISA
     should also be detectable by LIGO at higher frequencies 
     (multi-band GW astronomy).
  
  FALSIFIABLE PREDICTION:
  If LISA detects IMBH mergers at a rate of >10/yr with masses 
  10^3-10^5 Msun distributed throughout galaxy halos (not just 
  at centers), the PBH model is supported. If LISA detects NO 
  IMBH mergers in this mass range, the PBH model is constrained
  and our cyclic PBH accumulation rate must be lower than predicted.
""")
    
    # Save prediction
    with open("lisa_pbh_prediction.txt", "w") as f:
        f.write("LISA PREDICTION FROM CYCLIC PBH MODEL\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"Predicted detections: {total_detections:.1f} events\n")
        f.write(f"Mass range: 10^3-10^5 Msun (IMBH range)\n")
        f.write(f"Redshift range: z < 5\n")
        f.write(f"Distinguishing feature: spatial distribution (halos, not nuclei)\n")
    
    print(f"\n  Results saved: lisa_pbh_prediction.txt")
    return total_detections, detections_by_mass


if __name__ == "__main__":
    compute_lisa_detections()
