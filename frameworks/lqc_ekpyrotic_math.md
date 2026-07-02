# LQC + Ekpyrotic: Mathematical Formalization

## I. The Full System of Equations

### 1.1 Modified Friedmann Equation (LQC)
```
H² = (κ/3) ρ (1 - ρ/ρ_c)
```
where κ = 8πG, ρ_c ≈ 0.41 M_Pl^4 ≈ 4.2 × 10^93 g/cm³

### 1.2 Modified Raychaudhuri Equation
```
ȧ/a = -κ/6 (ρ + 3p)(1 - 2ρ/ρ_c) - κ/3 ρ²/ρ_c
```
This reduces to GR when ρ << ρ_c. At ρ = ρ_c, the quantum correction dominates and flips the sign.

### 1.3 Conservation (Continuity)
```
ρ̇ + 3H(ρ + p) = 0
```
Holds for total energy-momentum. For multiple fluids, each with negligible interaction, individual conservation holds.

### 1.4 Ekpyrotic Scalar Field
The ekpyrotic field φ has a steep negative exponential potential:
```
V(φ) = -V₀ exp(-√(2/ε) · φ/M_Pl)
```
where ε >> 1 (typically ε = 20-100).

Energy density and pressure:
```
ρ_φ = ½ φ̇² + V(φ)
p_φ = ½ φ̇² - V(φ)
```

Equation of state:
```
w_φ = p_φ/ρ_φ = (½ φ̇² - V(φ)) / (½ φ̇² + V(φ))
```

During ekpyrotic scaling solution (which dominates the contracting phase):
```
w_φ = 2ε/3 - 1
```
For ε = 50, w_φ ≈ 32 — extremely stiff.

### 1.5 Field Equation of Motion
From the continuity equation for the scalar field:
```
φ̈ + 3Hφ̇ + V'(φ) = 0
```
where V'(φ) = dV/dφ = -√(2/ε) V(φ)/M_Pl

### 1.6 Full Coupled System
The complete background evolution is governed by:

```
H² = (κ/3)(ρ_φ + ρ_r)(1 - (ρ_φ + ρ_r)/ρ_c)
φ̈ + 3Hφ̇ + V'(φ) = 0
ρ̇_r + 4Hρ_r = 0    (radiation, p_r = ρ_r/3)
ρ_φ = ½ φ̇² + V(φ)
```

With initial conditions in the contracting phase.

---

## II. The Ekpyrotic Contraction Phase (ρ << ρ_c)

### 2.1 Scaling Solution
In the regime where the ekpyrotic field dominates and ρ << ρ_c:
- LQC correction ≈ 1 → standard GR
- The field follows a scaling attractor:

```
φ(t) = M_Pl √(2/ε) ln(-√(V₀/ε) t)
t < 0, going toward t = 0⁻
```

```
a(t) ∝ (-t)^{1/ε}
```
Scale factor decreases very slowly (since 1/ε << 1) while t → 0⁻.

```
H(t) = 1/(ε t)
```
Negative for t < 0 (contraction).

```
ρ_φ(t) = (M_Pl / ε²) t⁻²
```
Increases as t → 0⁻.

### 2.2 Why This Solves the Problems
- **Horizon problem**: During ekpyrotic contraction, the comoving Hubble radius |aH|⁻¹ shrinks, allowing causal contact
- **Flatness problem**: The ekpyrotic phase drives Ω → 1 as it progresses
- **No inflaton needed**: The field with steep potential provides the required dynamics

### 2.3 Exit from Ekpyrotic Phase
As ρ_φ → ρ_c, the LQC correction becomes important. The field eventually reaches a point where the bounce occurs. This is calculated numerically.

---

## III. The Bounce Transition

### 3.1 Bounce Conditions
At the bounce (t = t_b, where H = 0):

```
ρ(t_b) = ρ_c
H(t_b) = 0
ą(t_b) = 0 (second derivative at bounce)
```

The bounce occurs when the LQC repulsion balances the gravitational attraction:
```
ą/a |_{t_b} = -κ/3 ρ_c + (κ/6) ρ_c (ρ_c + 3p)/ρ_c = -κ/3 ρ_c + κ/6 (ρ_c + 3p) = κ/6 (3p - ρ_c)
```

For a bounce (ą > 0), we need:
```
3p > ρ_c  at the bounce
```

### 3.2 Energy Conversion at the Bounce
The ekpyrotic field's kinetic energy at the bounce is converted into:
- Thermal radiation (reheating)
- Possibly other particle species

The reheating temperature after the bounce:
```
T_reheat = (ρ_c / (π² g*/30))^{1/4}
```
where g* ≈ 100-200 (effective degrees of freedom).

### 3.3 Bounce Duration
The bounce is extremely brief — lasting a few Planck times (~10^-43 s). The universe goes from ρ ≈ ρ_c to ρ << ρ_c in this window. After the bounce:
- Universe emerges in a hot, expanding state
- This looks like a standard Big Bang from the inside
- Standard ΛCDM evolution takes over

---

## IV. Perturbations

### 4.1 Gauge-Invariant Variables
For scalar perturbations, we use the Mukhanov-Sasaki variable v:

```
v = z · ζ
```
where ζ is the comoving curvature perturbation (gauge-invariant) and z = a φ̇ / H (for scalar field).

### 4.2 Scalar Perturbation Equation
```
v'' + (k² - z''/z) v = 0
```
where ' denotes derivative with respect to conformal time τ (dτ = dt/a).

The effective mass term z''/z contains all the background dynamics, including the bounce.

### 4.3 Ekpyrotic Perturbations
During the ekpyrotic contraction phase, the perturbation equation has a specific form:

For an ekpyrotic field, the curvature perturbation ζ evolves as:
```
ζ' = H/(φ') · δφ + ...
```

Key feature: during ekpyrotic contraction, ζ is **not conserved** — it evolves, and the spectrum is generated differently than in inflation.

### 4.4 Tensor Perturbations
For gravitational waves (tensor perturbations h_ij):

```
h'' + 2(a'/a) h' + k² h = 0
```

or equivalently:
```
μ'' + (k² - a''/a) μ = 0
```
where μ = a · h.

### 4.5 Key Difference from Inflation
- **Inflation**: Scalar perturbations from zero-point fluctuations of inflaton; nearly scale-invariant spectrum
- **Ekpyrotic**: Scalar perturbations from fluctuations of the ekpyrotic field; also nearly scale-invariant
- **Tensor (B-mode)**: Inflation predicts detectable tensor modes (r ~ 0.01-0.1); ekpyrotic predicts negligible tensor modes (r << 10⁻⁴)

**This is the smoking gun discriminant.**

### 4.6 Non-Gaussianity
The bispectrum (three-point correlation) is a powerful discriminant:

- Inflation: f_NL ~ O(ε, η) << 1 (typically ~ 0.01)
- Ekpyrotic: f_NL ~ ±O(1) to ±O(10) (equilateral shape, detectable by Planck)

This is model-dependent. Specific ekpyrotic potentials predict:
- Single-field ekpyrotic: f_NL = 25/12 ≈ 2 (positive)
- Certain multi-field ekpyrotic: f_NL can be larger or negative

---

## V. Observable Predictions Summary

| Quantity | Inflation | Ekpyrotic (LQC) |
|----------|-----------|-----------------|
| n_s | 1 - 6ε + 2η ≈ 0.96-0.97 | 0.96-0.98 |
| r | 16ε > 10⁻³ | << 10⁻⁴ |
| f_NL | ~ 0.01 | ~ 1-10 |
| dn_s/dlnk | ~ -0.001 | Depends on bounce |
| Running of running | ~ 0 | May be non-zero |

---

## VI. Numerical Implementation Plan

### 6.1 Background Evolution (Solver 1)
Solve:
```
φ̈ + 3Hφ̇ - √(2/ε) V₀ exp(-√(2/ε) φ/M_Pl) / M_Pl = 0
H² = κ/3 (½φ̇² + V(φ) + ρ_r)(1 - (½φ̇² + V(φ) + ρ_r)/ρ_c)
```

With variables:
- φ (field value), φ̇ (field velocity)
- a (scale factor)
- ρ_r (radiation density)
- t (time)

### 6.2 Initial Conditions (Contracting Phase)
Start in the contracting branch (H < 0) with:
- φ deep in the negative potential (large |φ|, φ → -∞)
- φ̇ follows the scaling attractor
- ρ_r ≈ 0 initially (radiation generated at the bounce)
- a normalized appropriately (e.g., a = 1 at some reference time)

### 6.3 Integration
1. Evolve forward in time from contracting phase
2. Watch for H → 0 (bounce)
3. Use event detection to find precise bounce point
4. Continue through bounce into expanding phase
5. Extract observables from the solution

### 6.4 Perturbations (Solver 2 - Future)
1. For each k-mode, solve the Mukhanov-Sasaki equation through the background
2. Match initial conditions at early times (Bunch-Davies vacuum in contracting phase?)
3. Read out the power spectrum P_s(k) after the bounce
4. Compute n_s from P_s(k) ∝ k^{n_s - 1}
5. Compute r from tensor power spectrum
6. Compare with Planck data

---

## VII. Code Architecture

```
simulations/
├── background/
│   ├── lqc_friedmann.py      # Modified Friedmann equation
│   ├── ekpyrotic_field.py    # Scalar field potential + equations
│   ├── bounce_solver.py      # ODE integration through bounce
│   └── analysis.py           # Extract bounce parameters
├── perturbations/
│   ├── mukhanov_sasaki.py    # Scalar perturbation solver
│   ├── tensor_modes.py       # Gravitational wave solver
│   └── spectra.py            # Power spectrum computation
├── observables/
│   ├── cmb_power.py          # C_l computation
│   ├── bispectrum.py         # Non-Gaussianity
│   └── fitting.py            # MCMC comparison with data
└── utils/
    ├── units.py              # Cosmological units + constants
    ├── interpolation.py      # Spline for background → perturbations
    └── plotting.py           # Visualization
```
