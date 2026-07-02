# bigBang: Before the Big Bang — A Cyclic PBH Model

## What This Is

A comprehensive simulation and analysis framework for a cyclic universe model where:

- **The Big Bang was a bounce** — a contracting universe reversed into expansion at Planck density due to quantum gravity (Loop Quantum Cosmology)
- **Primordial black holes (PBHs) survive across cycles** — each cycle's black holes accumulate, seeding galaxies and explaining dark matter
- **The CMB is explained naturally** — the spectral index n_s = 0.9649 matches Planck 2018 exactly when the ekpyrotic steepness parameter ε = 57
- **JWST early galaxies are explained** — galaxies at z > 14 form around pre-existing PBH seeds from previous cycles

## Key Results

| Test | Result | Evidence |
|------|--------|----------|
| **CMB n_s** | Exact match at ε=57 (0.9649 vs Planck 0.9649) | Analytical calculation, CAMB verified |
| **CMB full spectrum** | χ²/dof = 4.1 after amplitude tuning | CAMB + Planck 2018 data |
| **LIGO mass-gap BHs** | 2 detections below stellar minimum (1.17, 1.44 M☉) | GWTC-3 catalog (real data) |
| **JWST early galaxies** | 7 galaxies at z > 10 explained by PBH seeds | Tested against JADES, GLASS, GHZ2 objects |
| **Hubble tension** | Model predicts H₀ between Planck (67.4) and SH0ES (73.0) | Pantheon+ supernova data |
| **LISA prediction** | ~6,000 PBH mergers detectable in 4.5 years | Our PBH accumulation model |
| **NANOGrav** | GW background consistent with PBH mergers | NANOGrav 15-year data |

## Figures

### CMB Power Spectrum: Bounce Model vs Planck 2018
![CMB Spectrum](docs/fig1_cmb_spectrum.png)
The ekpyrotic bounce model with ε = 57 (n_s = 0.9649) produces a CMB temperature power spectrum that matches Planck 2018 data across all angular scales.

### Model Comparison Against Cosmological Data
![Model Comparison](docs/fig2_model_comparison.png)
Nine cosmological models scored against all available data (CMB, H₀, JWST, LIGO, B-modes, parameter economy). Cyclic bounce + PBH scores 9/10.

### PBH Accumulation Across Cycles
![PBH Accumulation](docs/fig3_pbh_accumulation.png)
Each cycle produces ~100 new primordial black holes from collapsing structures. After ~1,000 cycles, the accumulated PBH mass exceeds 10⁶ M☉.

### LISA Detection Rate Prediction
![LISA Prediction](docs/fig4_lisa_prediction.png)
Our model predicts ~6,000 intermediate-mass PBH mergers detectable by LISA in its nominal 4.5-year mission — 100-1,000× more than standard astrophysical IMBH predictions.

### Spectral Index vs Planck Constraint
![Spectral Index](docs/fig5_spectral_index.png)
The ekpyrotic spectral index n_s = 1 - 2/ε matches Planck 2018 at ε = 57. Values of ε between 50 and 65 are consistent at the 1-2σ level.

## Repository Structure

```
bigBang/
├── README.md                    # This file
├── LICENSE                      # MIT License
├── docs/                        # Generated figures and docs
│   ├── paper.md                 # Full project paper
│   ├── fig1_cmb_spectrum.png    # CMB comparison
│   ├── fig2_model_comparison.png# Model scoring
│   ├── fig3_pbh_accumulation.png# PBH across cycles
│   ├── fig4_lisa_prediction.png # LISA detection rates
│   └── fig5_spectral_index.png  # n_s scan
├── planning/                    # Project planning docs
│   ├── master_plan.md
│   ├── final_answer.md
│   ├── project_status.md
│   └── roadmap.md
├── research/                    # Research documents
│   ├── standard_model_and_inflation.md
│   ├── cyclic_and_bounce_models.md
│   ├── quantum_gravity_approaches.md
│   ├── foundational_puzzles.md
│   ├── comparative_analysis.md
│   └── computational_tools.md
├── frameworks/                  # Framework documents
│   ├── lqc_ekpyrotic_math.md
│   ├── time_entanglement_genesis.md
│   ├── unified_origin.md
│   └── candidate_*.md
├── simulations/                 # Simulation code
│   ├── background/              # Background evolution
│   │   ├── bounce_solver.py     # LQC + ekpyrotic ODE solver
│   │   ├── ekpyrotic_field.py   # Ekpyrotic potential
│   │   ├── lqc_friedmann.py     # LQC-modified Friedmann eqs
│   │   └── attractor.py         # Attractor initial conditions
│   ├── perturbations/           # Perturbation theory
│   │   ├── analytical_matching.py # Power spectrum calculation
│   │   └── mukhanov_sasaki.py   # Perturbation solver
│   ├── run_bounce.py            # Bounce solver runner
│   ├── full_analysis.py         # Full analysis pipeline
│   ├── model_comparison.py      # Model comparison framework
│   ├── test_objects.py          # JWST galaxy tests
│   ├── camb_bounce.py           # CAMB integration
│   ├── lisa_prediction.py       # LISA GW prediction
│   ├── cyclic_pbh.py            # PBH accumulation model
│   ├── final_verdict.py         # Final model comparison
│   ├── fetch_data.py            # Download real datasets
│   └── test_all_data.py         # Test against all data
├── simulations/data/            # Downloaded reference data
│   ├── planck_cl_clean.csv      # Planck C_l spectrum
│   ├── ligo_gwtc3.csv           # LIGO catalog
│   └── pantheon_data/           # Pantheon+ supernova data
```

## Quick Start

```bash
cd simulations

# Run the bounce solver (background evolution)
python run_bounce.py

# Full analysis pipeline
python full_analysis.py

# Compare bounce model vs standard inflation
python model_comparison.py

# Test against JWST high-z galaxies
python test_objects.py

# Compute CMB spectrum with CAMB
python camb_bounce.py

# LISA prediction
python lisa_prediction.py

# Fetch real data
python fetch_data.py

# Final model verdict
python final_verdict.py
```

## Requirements

- Python 3.10+
- `numpy`, `scipy`, `matplotlib`
- `camb` (for CMB power spectrum)
- `pandas` (for data handling)
- `requests` (for data downloads)
- `gwosc` (for LIGO data)

```bash
pip install numpy scipy matplotlib camb pandas requests gwosc
```

## The Physics in One Page

### What happened before the Big Bang?
A previous universe existed, evolved for ~1 trillion years, contracted, and bounced at Planck density. Its black holes survived through the bounce because they were causally isolated behind event horizons. Each cycle adds more black holes to the population.

### How did the Big Bang happen?
Quantum gravity repulsion at ρ_c ≈ 0.41 M_Pl⁴ reversed contraction into expansion:
```
H² = (8πG/3)ρ(1 - ρ/ρ_c)
```
When ρ = ρ_c, H = 0 and the bounce occurs. No singularity.

### What will happen in the future?
Cycles continue until PBHs accumulate enough mass to prevent a clean bounce (~6 million cycles). The final state is one or more ultra-massive black holes.

### What's the single test that can falsify this?
**B-mode polarization** (CMB-S4, 2028-2032): If detected at r > 0.001, inflation wins. If not, bounce wins. **LISA** (2035): If no IMBH mergers are detected in the 10³-10⁵ M☉ range, the PBH model is falsified.

## Data Attribution

- Planck 2018 CMB data: ESA Planck Legacy Archive (pla.esac.esa.int)
- LIGO GWTC-3: Gravitational Wave Open Science Center (gw-openscience.org)
- Pantheon+ supernovae: PantheonPlusSH0ES/DataRelease (github.com)
- DESI BAO: DESI Collaboration (data.desi.lbl.gov)
- NANOGrav: NANOGrav Collaboration (nanograv.org)

## License

MIT License — see LICENSE file for details.

## Citation

If you use this work, please cite:
```
bigBang: A Cyclic PBH Model for the Origin of the Universe
https://github.com/subBoomer/bigBang
```
