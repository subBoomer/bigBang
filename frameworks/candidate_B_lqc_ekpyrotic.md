# Candidate B: LQC Bounce + Ekpyrotic Contraction

## Core Idea
Instead of inflation after the bounce, the universe experiences a **slow contraction phase before the bounce**. This contraction smooths and flattens the universe (replacing inflation's role). The LQC bounce replaces the singularity. No inflaton needed.

## The Lifecycle
```
Previous expansion → [Turnaround] → Slow contraction (ekpyrotic) → [Planck density] → QUANTUM BOUNCE → Hot Big Bang → ΛCDM → ...
                                                                    (torsion/LQC repulsion)
```

This forms a **cyclic universe** (if the turnaround is driven by dark energy) or a **single bounce** (if the contraction phase had its own separate origin).

## Core Equations

### Ekpyrotic Contraction Phase
The ekpyrotic phase is driven by a scalar field φ with a steep, negative exponential potential:
```
V(φ) = -V₀ exp(-√(2/ε) · φ/M_Pl)
```
where ε > 1 (typically ε ≈ 20-100) — much steeper than inflation's ε < 1.

During contraction, the equation of state w = p/ρ satisfies:
```
w = 2ε/3 - 1
```
For ε > 1: w > -1/3 (less negative than dark energy). For ε >> 1: w ≈ large positive.

### Modified Friedmann Equation (LQC + Ekpyrotic)
During contraction, as density approaches ρ_c:
```
H² = (8πG/3)ρ(1 - ρ/ρ_c) - k/a²
```
where k is curvature (which is suppressed by the ekpyrotic phase).

With the ekpyrotic field equation:
```
φ̈ + 3Hφ̇ = V'(φ)
```
During contraction (H < 0), φ rolls toward -∞, V(φ) → -∞ (very steeply).

### Scale Factor Evolution
During ekpyrotic contraction:
```
a(t) ∝ (-t)^p    where p = 1/ε << 1
```
So a(t) decreases very slowly compared to radiation/matter domination. This is the key: the universe contracts very slowly while the ekpyrotic field dominates, allowing smoothing.

### Bounce from LQC
At ρ ≈ ρ_c, the LQC correction kicks in:
```
H² = (8πG/3)ρ(1 - ρ/ρ_c)
```
The bounce occurs naturally. The ekpyrotic field's energy converts to radiation during/after the bounce.

### Entropy Problem in Cyclic Version
In the cyclic version, dark energy drives the turnaround:
- After expansion, dark energy causes accelerated expansion → dilutes matter/radiation
- Universe becomes nearly empty → ekpyrotic field dominates → slow contraction begins
- **Problem**: Entropy accumulates cycle to cycle. CCC avoids this via conformal rescaling; the cyclic ekpyrotic model must also solve this.

Ijjas & Steinhardt (2022) proposed a resolution: black holes evaporate completely during the dark-energy-dominated phase, releasing their entropy as thermal radiation which is then diluted by expansion to negligible levels by the next bounce.

## Observable Predictions

| Observable | Prediction | vs Inflation |
|-----------|------------|-------------|
| Spectral index n_s | ~0.965-0.975 (slightly red) | Similar |
| **Tensor-to-scalar ratio r** | **r << 10^-4** (extremely small) | Much lower than inflation (r ~ 0.01-0.1) |
| Non-Gaussianity f_NL | Distinctive: f_NL ≈ ±5 (specific shape) | Inflation: f_NL ~ 0.01-0.1 |
| Running of n_s | Typically negative | Similar |
| **B-mode polarization** | **Undetectable by CMB-S4** | Key discriminant! |
| Primordial black holes | Different abundance predictions | |

**This is the key discriminant**: If CMB-S4 detects primordial B-modes, inflation is favored. If not, ekpyrotic/bounce models gain credibility.

## Key Free Parameters
1. Ekpyrotic field potential parameters (V₀, ε)
2. Initial conditions for φ before contraction
3. Bounce dynamics (duration of ekpyrotic phase)
4. Turnaround mechanism (if cyclic)

## Gaps & Unknowns — Where We Need to Invent
1. **BKL instability**: In contracting universes, anisotropies grow faster than in expansion. Do they destroy the ekpyrotic smoothing? This needs careful analysis.
2. **Gravitational wave production**: During the ekpyrotic phase, gravitational waves have a blue spectrum (more power at small scales) — does this cause problems?
3. **Non-Gaussianity**: The predicted f_NL is at the edge of Planck constraints. Different ekpyrotic potentials give different signs/sizes — which is right?
4. **Turnaround mechanism**: What causes the transition from expansion to contraction? Dark energy is one candidate, but we don't understand dark energy.

## Mathematical Development Needed
1. Solve the modified Friedmann with ekpyrotic field → derive full trajectory
2. Analyze scalar perturbations through the ekpyrotic phase + bounce
3. Calculate f_NL and compare with Planck bounds
4. Study BKL instability growth during ekpyrotic contraction (numerical)
5. Model the bounce transition (Ekpyrotic → radiation)

## Strengths
- No inflaton needed
- No multiverse problem
- Predictive and falsifiable
- Solves horizon/flatness without exponential expansion
- Naturally exponential contraction produces scale-invariant spectrum (alternative mechanism)

## Weaknesses
- BKL instability potentially problematic (needs detailed study)
- Ekpyrotic potential must be very steep (fine-tuning concerns)
- The "previous cycle" origin still unexplained
- Turnaround mechanism (expansion→contraction) not understood
- More complex technically than inflation or LQC alone
