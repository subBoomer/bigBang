# Candidate D: Causal Set + Loop Quantum Cosmology

## Core Idea
Spacetime is fundamentally a **discrete causal set** (events + causal relations). LQC's effective dynamics describes the large-scale behavior of this discrete structure when coarse-grained. The continuum is emergent. The Big Bang is not a singularity but a **phase transition** in the causal set's growth.

## The Lifecycle
```
[Causal Set Growth (Classical Sequential Growth)] → [Continuum Emergence at large scales] → [LQC Effective Dynamics] → [Bounce] → [Structure Formation] → ...
                                                                    (coarse-graining)
```

## Core Equations

### Causal Set Axioms
A causal set C satisfies:
- **Reflexive**: x ≺ x
- **Antisymmetric**: x ≺ y ≺ x ⇒ x = y
- **Transitive**: x ≺ y ≺ z ⇒ x ≺ z
- **Locally finite**: {y | x ≺ y ≺ z} is finite

The slogan: **"Order + Number = Geometry"** — the causal order gives the conformal structure; the number of elements gives the volume.

### Classical Sequential Growth (CSG)
Causal sets grow one element at a time. New elements are added with probabilities determined by the existing causal structure.

For a transition from a causal set C_n to C_{n+1} (adding element e):
```
P(C_n → C_{n+1}) ∝ λ^k
```
where k is the number of existing elements that precede e, and λ is a free parameter (related to the cosmological constant).

### Sprinkling into Continuum
To recover a continuum spacetime, we sprinkle points into the manifold using a Poisson process:
```
P(n points in volume V) = (ρV)^n e^{-ρV} / n!
```
where ρ is the fundamental density (~1/Planck volume).

### Connection to LQC
LQC's discrete geometry (area/volume quanta) corresponds to coarse-graining the causal set:
- **Number of causet elements** in a region ∝ spacetime volume (from the Hauptvermutung)
- **Area** = sum of spin network edges crossing a surface
- The **LQC bounce** corresponds to the regime where the causal set is too sparse to support a well-defined continuum geometry

### Effective Dynamics
When the causal set is sufficiently dense (volume >> Planck volume), the effective dynamics approaches GR + LQC corrections. The discrete Einstein-Hilbert action on a causal set is:
```
S = (1/16πG) Σ (R + 2Λ) ΔV_i
```
where R is computed from the causal set's Benincasa-Dowker action, which approximates the Ricci scalar for manifold-like causal sets.

### The "Bounce" as a Phase Transition
In this framework, the Big Bang is not a bounce of a pre-existing continuum geometry. Instead:
1. The causal set grows from an **initial element** (or set of elements) — this is the "beginning"
2. At early times (small causet), there is no continuum geometry
3. As the causet grows, continuum geometry **emerges**
4. The "bounce" is the transition from pre-geometric to geometric phase
5. LQC effective dynamics is recovered after the transition

This potentially explains what "before the Big Bang" means: it was a **pre-geometric phase** where spacetime as we know it didn't exist.

## Observable Predictions

| Observable | Prediction | Notes |
|-----------|------------|-------|
| **Lorentz invariance violations** | Tiny but potentially detectable | Causal sets are Lorentz invariant by construction (Poisson sprinkling) → should preserve Lorentz symmetry |
| **Modified dispersion relations** | Very subtle | From discreteness |
| **Dark energy as causet effect** | Λ may be emergent from causet discreteness | Sorkin's "cosmological constant from causal set" program — fluctuation in number of causet elements produces Λ |
| **Imprint in CMB** | Phase-coherent features from pre-geometric phase | Very speculative |
| **Quantum gravity effects at low energies** | Swerves — small random deviations from geodesic motion | Very small, possibly detectable via precision astrometry |

## Key Free Parameters
1. Fundamental causet density ρ (near Planck density)
2. CSG growth parameters (λ, etc.)
3. The "initial" causal set (minimal seed)
4. How coarse-graining maps to LQC variables

## Gaps & Unknowns — Where We Need to Invent
1. **The Hauptvermutung**: The central conjecture of causal set theory is unproven — that a given causet can be faithfully embedded into only one spacetime on large scales. We can't fully trust causet predictions until this is resolved.
2. **Quantum dynamics**: CSG dynamics is classical (probabilistic, not quantum). We need a **quantum causal set dynamics** — this doesn't exist yet.
3. **Matter**: How do fields (inflaton, Higgs, etc.) emerge from the causal set? This is almost completely unexplored.
4. **The pre-geometric to geometric transition**: How exactly does continuum geometry emerge from the causet? We need to understand this to make predictions.
5. **Initial causet**: What is the "initial" causal set? A single element? A set with some structure? This determines everything but we don't know.

## Mathematical Development Needed
1. Develop a toy model of causet growth that transitions to LQC effective dynamics
2. Study the emergence of LQC's discrete geometry from causal set sprinkling
3. Simulate causet growth numerically and look for continuum phase
4. Derive the effective action from causal set dynamics → compare with LQC
5. Explore whether the "initial causet" can be determined by self-consistency

## Strengths
- Most fundamental approach — spacetime is not assumed, it emerges
- Lorentz invariance naturally preserved (unlike lattice approaches)
- Resolves the singularity without any special mechanism
- Could explain the cosmological constant (Sorkin's fluctuation model)
- LQG provides the geometric observables; causets provide the causal structure

## Weaknesses
- Least developed of all candidates (many open problems)
- Extremely hard to extract testable predictions
- Quantum dynamics is missing — current CSG dynamics is classical
- Including matter is very challenging
- The bridge between causets and LQC is our invention, not established science
