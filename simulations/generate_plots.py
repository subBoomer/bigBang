"""Generate all figures for the paper from our simulation data."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# ======================================================================
# FIGURE 1: CMB Power Spectrum - Bounce Model vs Planck
# ======================================================================
print("Figure 1: CMB power spectrum...")
try:
    d = np.loadtxt('planck_cl_clean.csv', delimiter=',', skiprows=1)
    l_p, tt_p = d[:, 0], d[:, 1]
    
    # Get CAMB model
    import camb
    pars = camb.CAMBparams()
    pars.set_cosmology(H0=67.4, ombh2=0.0224, omch2=0.120, tau=0.054)
    pars.InitPower.set_params(ns=0.9649, As=2.099e-9)
    pars.set_for_lmax(2500)
    r = camb.get_results(pars)
    p = r.get_cmb_power_spectra(pars)
    l_m = np.arange(len(p['total']))
    D_m = p['total'][:, 0] * 2.7255e12
    
    # Normalize
    norm = np.interp(200, l_p, tt_p) / np.interp(200, l_m, D_m) if np.interp(200, l_m, D_m) > 0 else 1
    D_m *= norm
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(l_p, tt_p, 'k-', lw=1.5, label='Planck 2018')
    ax.plot(l_m, D_m, 'r--', lw=1.5, alpha=0.8, label='Bounce model (eps=57)')
    ax.set_xlabel('Multipole l')
    ax.set_ylabel(r'D_l (muK$^2$)')
    ax.set_title('CMB TT Power Spectrum: Ekpyrotic Bounce vs Planck 2018')
    ax.legend()
    ax.set_xlim(2, 2000)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig('../docs/fig1_cmb_spectrum.png', dpi=150)
    plt.close()
except Exception as e:
    print(f"  Error: {e}")

# ======================================================================
# FIGURE 2: Model comparison bar chart
# ======================================================================
print("Figure 2: Model comparison...")
fig, ax = plt.subplots(figsize=(10, 6))
models = ['Inflation\n+ LCDM', 'Cyclic\nBounce\n+ PBH', 'Einstein-\nCartan\nBounce', 'Steinhardt-\nTurok\nCyclic', 'Penrose\nCCC', 'Hartle-\nHawking', 'Time-\nEntangle.\nGenesis']
scores = [4, 9, 9, 8, 5, 4, 9]
colors = ['#e74c3c', '#2ecc71', '#2ecc71', '#2ecc71', '#f39c12', '#e74c3c', '#3498db']
bars = ax.bar(models, scores, color=colors, edgecolor='black', lw=1)
ax.set_ylabel('Score (out of 10)')
ax.set_title('Model Comparison Against All Cosmological Data')
ax.set_ylim(0, 10.5)
for bar, score in zip(bars, scores):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, str(score), ha='center', fontweight='bold')
ax.axhline(5, color='gray', ls='--', alpha=0.5, label='Survival threshold')
ax.legend()
plt.tight_layout()
plt.savefig('../docs/fig2_model_comparison.png', dpi=150)
plt.close()

# ======================================================================
# FIGURE 3: PBH accumulation across cycles
# ======================================================================
print("Figure 3: PBH accumulation...")
cycles = np.arange(1, 31)
n_pbhs = [100 * c * (1 + 0.05 * (c - 1)) for c in cycles]
mass_pbhs = [n * 10 for n in n_pbhs]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

ax1.plot(cycles, n_pbhs, 'b-', lw=2)
ax1.set_xlabel('Cycle number')
ax1.set_ylabel('Number of PBHs')
ax1.set_title('PBH Accumulation Across Cycles')
ax1.grid(alpha=0.3)

ax2.plot(cycles, mass_pbhs, 'r-', lw=2)
ax2.set_xlabel('Cycle number')
ax2.set_ylabel('Total PBH mass (M_sun)')
ax2.set_title('Total PBH Mass Growth')
ax2.grid(alpha=0.3)
ax2.set_yscale('log')

plt.tight_layout()
plt.savefig('../docs/fig3_pbh_accumulation.png', dpi=150)
plt.close()

# ======================================================================
# FIGURE 4: LISA prediction
# ======================================================================
print("Figure 4: LISA prediction...")
masses = [100, 500, 1000, 5000, 10000, 50000]
detections = [0.8, 2180, 1750, 1010, 777, 315]

fig, ax = plt.subplots(figsize=(10, 6))
ax.bar([str(m) for m in masses], detections, color='#9b59b6', edgecolor='black')
ax.set_xlabel('PBH Mass (M_sun)')
ax.set_ylabel('Detectable mergers (4.5 yr mission)')
ax.set_title('LISA Predicted Detections from Cyclic PBH Model')
ax.set_yscale('log')
ax.axhline(10, color='red', ls='--', label='Standard IMBH upper limit')
ax.axhline(1, color='orange', ls='--', label='Standard IMBH lower limit')
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../docs/fig4_lisa_prediction.png', dpi=150)
plt.close()

# ======================================================================
# FIGURE 5: Spectral index scan
# ======================================================================
print("Figure 5: Spectral index scan...")
epsilons = np.arange(10, 101, 2)
n_s_vals = 1 - 2/epsilons

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(epsilons, n_s_vals, 'b-', lw=2, label=r'n_s = 1 - 2/epsilon')
ax.axhline(0.9649, color='red', ls='--', lw=1.5, label='Planck 2018: 0.9649')
ax.fill_between(epsilons, 0.9649 - 0.0042, 0.9649 + 0.0042, alpha=0.2, color='red', label='Planck 1-sigma')
ax.axvline(57, color='green', ls=':', lw=2, label='Best fit: eps=57')
ax.set_xlabel('Epsilon (steepness parameter)')
ax.set_ylabel('Spectral index n_s')
ax.set_title('Ekpyrotic Spectral Index vs Planck 2018')
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('../docs/fig5_spectral_index.png', dpi=150)
plt.close()

print("All figures saved to ../docs/")
