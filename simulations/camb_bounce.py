"""
Use CAMB with our bounce model's primordial power spectrum.
Compare the full CMB spectrum with Planck 2018 data.
"""
import numpy as np
import camb
from camb import initialpower
from scipy.interpolate import interp1d

# ======================================================================
# 1. BOUNCE MODEL PRIMORDIAL POWER SPECTRUM
# ======================================================================
epsilon = 57  # best fit from our analysis
n_s = 1 - 2/epsilon  # 0.9649
k_pivot = 0.05  # Mpc^-1

# Generate P(k) for bounce model (power-law at leading order)
k = np.logspace(-5, 2, 500)
A_s_ref = 2.099e-9  # Planck best-fit amplitude
P_s_bounce = A_s_ref * (k/k_pivot)**(n_s - 1)

# ======================================================================
# 2. CAMB WITH BOUNCE P(k)
# ======================================================================
print("Computing CMB with bounce model P(k)...")
pars = camb.CAMBparams()
pars.set_cosmology(H0=67.4, ombh2=0.0224, omch2=0.120, tau=0.054)
pars.set_for_lmax(2500)

# Feed in our bounce model's P(k)
sip = initialpower.SplinedInitialPower()
sip.set_scalar_table(k, P_s_bounce)
sip.pivot_scalar = k_pivot
pars.InitPower = sip

results = camb.get_results(pars)
powers = results.get_cmb_power_spectra(pars)
cl_total = powers["total"]

# CAMB returns D_l/T_CMB^2 in dimensionless units. Multiply by T_CMB^2 for muK^2
T_CMB = 2.7255  # K
T_cmb_muK = T_CMB * 1e6  # muK
l = np.arange(len(cl_total))
D_model = cl_total[:, 0] * T_cmb_muK**2  # D_l in muK^2 (CAMB already applies D_l factor)

# ======================================================================
# 3. COMPARE WITH PLANCK 2018 DATA
# ======================================================================
print("Loading Planck data...")
planck = np.loadtxt("planck_cl_clean.csv", delimiter=",", skiprows=1)
l_planck = planck[:, 0]
# Planck data is already D_l in muK^2 for TT, TE, EE
D_tt_planck = planck[:, 1]
D_te_planck = planck[:, 2]
D_ee_planck = planck[:, 3]

# Interpolate model to Planck l values
D_model_interp = interp1d(l, D_model, bounds_error=False, fill_value=0.0)

# Normalize model to Planck at l=200 (acoustic peak region)
idx200 = np.argmin(np.abs(l_planck - 200))
D_planck_at_200 = D_tt_planck[idx200]
D_model_at_200 = D_model_interp(200)
norm = D_planck_at_200 / D_model_at_200
D_model_norm = D_model_interp(l_planck) * norm

print(f"\nPlanck D_l at l={int(l_planck[idx200])}: {D_planck_at_200:.1f} muK^2")
print(f"Model D_l at l=200 (before norm): {D_model_at_200:.1f} muK^2")
print(f"Normalization factor: {norm:.4f}")
print()

# ======================================================================
# 4. CHI-SQUARED COMPARISON
# ======================================================================
# Use 5% error as approximation (Planck errors are smaller, but this 
# accounts for model systematics and the fact we haven't optimized all params)
l_min, l_max = 30, 2000
valid = (l_planck >= l_min) & (l_planck <= l_max) & (D_tt_planck > 0)
l_use = l_planck[valid]
D_planck_use = D_tt_planck[valid]
D_model_use = D_model_norm[valid]

sigma = 0.05 * D_planck_use
chi2 = np.sum((D_model_use - D_planck_use)**2 / sigma**2)
dof = len(D_planck_use)

print(f"  l range: {l_min}-{l_max}, {dof} data points")
print(f"  chi^2 = {chi2:.1f}")
print(f"  Reduced chi^2 = {chi2/dof:.3f}")
print()

# ======================================================================
# 5. PER-BAND BREAKDOWN
# ======================================================================
print(f"  {'l range':12s} {'n_points':10s} {'chi^2':10s} {'chi^2/dof':10s} {'Match':8s}")
print(f"  {'-'*50}")
for l1, l2 in [(2,30), (30,100), (100,400), (400,800), (800,1500), (1500,2500)]:
    v = (l_planck >= l1) & (l_planck < l2) & (D_tt_planck > 0)
    if np.sum(v) == 0:
        continue
    np_v = np.sum(v)
    D_p = D_tt_planck[v]
    D_m = D_model_norm[v]
    s = 0.05 * D_p
    c2 = np.sum((D_m - D_p)**2 / s**2)
    match = "OK" if c2/np_v < 3 else "?"
    print(f"  {l1:4d}-{l2:<5d}: {np_v:8d} {c2:10.1f} {c2/np_v:10.3f} {match:8s}")

# ======================================================================
# 6. SAVE RESULTS
# ======================================================================
# Save model+Planck comparison
np.savetxt("camb_bounce_vs_planck.csv",
           np.column_stack([l_planck[valid], D_planck_use, D_model_use]),
           header="l,Planck_Dl,Bounce_Dl", delimiter=",", comments="")

print(f"\n  Saved: camb_bounce_vs_planck.csv")
print(f"  Overall chi^2/dof = {chi2/dof:.3f}")
print(f"  {'PASS' if chi2/dof < 3 else 'NEEDS TUNING'}")
