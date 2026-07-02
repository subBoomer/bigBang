# Quantum Gravity Approaches to Cosmology

## The Central Question
General Relativity + Quantum Mechanics = ???
At Planck scale (~10^-35 m, ~10^-43 s), both must be unified.

---

## I. Loop Quantum Gravity & Loop Quantum Cosmology

### The Basics
- **Approach**: Canonical quantization of GR (like quantizing the electromagnetic field)
- **Key insight**: Space is not continuous — it's made of discrete "atoms" of geometry
- **Fundamental objects**: Spin networks — graphs whose edges carry quantum numbers for area; nodes for volume

### Key Results
- **Area is quantized**: Smallest possible area ≈ 10^-70 m²
- **Volume is quantized**: Smallest possible volume ≈ 10^-105 m³
- **Discreteness**: The Big Bang's infinite density is impossible — there is a maximum density

### LQC — The Cosmological Subset
By assuming homogeneity and isotropy, LQG simplifies to LQC. This produces:
- The **effective Friedmann equation** with a quantum correction:
  ```
  H² = (8πG/3)ρ(1 - ρ/ρ_max)
  ```
  where ρ_max ≈ 0.41ρ_Planck ≈ 4.2 × 10^93 g/cm³

- **The Bounce**: When ρ = ρ_max, H = 0 → expansion stops → bounce
- The bounce is **universal** — it happens regardless of the matter content
- **Information preservation**: The quantum state evolves unitarily through the bounce

### Advantages
- Discrete space provides a natural cutoff (no infinities)
- Background-independent (doesn't assume a fixed spacetime)
- Resolves black hole singularities too
- Makes testable predictions for CMB

### Limitations
- Symmetry-reduced (full LQG is much harder to solve)
- Some quantization ambiguities (Immirzi parameter, factor ordering)
- No definitive contact with known particle physics (yet)
- Scale-invariant variants may not bounce

---

## II. String Theory Cosmology

### The Basics
- **Approach**: Fundamental objects are 1D strings, not 0D particles
- **Extra dimensions**: Requires 10D spacetime (6 curled up)
- **Branes**: D-dimensional extended objects (our universe may be a 3-brane)

### Cosmological Applications

#### String Gas Cosmology (Brandenberger & Vafa 1989)
- Universe begins as a hot gas of strings in 9+1 dimensions
- Strings have a minimum size (the string length ~10^-34 m)
- As the universe contracts, winding strings prevent 3 dimensions from shrinking → they become "frozen" at the string scale
- Only 3 spatial dimensions can grow large → explains why we see 3+1 dimensions
- No initial singularity needed

#### Brane Inflation / Ekpyrotic
- Inflation from brane separation in extra dimensions
- Or collisions between branes (see cyclic models)
- Dark energy could be related to brane dynamics

#### String Theory Landscape
- 10^500+ possible vacuum states (Calabi-Yau compactifications)
- Each vacuum has different physical constants
- Eternal inflation samples these → multiverse

### Advantages
- Unifies all forces (GR + QM + Standard Model interactions)
- Rich mathematical structure
- Predicts extra dimensions (could be tested at LHC, though not yet)

### Limitations
- **No unique prediction**: The landscape makes almost any observation compatible
- **Energy scales too high**: String scale is near Planck; can't directly test
- **Difficult cosmology**: Time-dependent string backgrounds are very hard to solve
- **Often requires fine-tuning**: Stabilizing extra dimensions is non-trivial

---

## III. Causal Set Theory (Sorkin, Rideout, Dowker)

### The Core Philosophy
"Order + Number = Geometry"

### What It Claims
Spacetime is fundamentally a **discrete set of events** related by causality (a partial order). The continuum spacetime we experience is an approximation — like how a fluid emerges from discrete molecules.

### Mathematical Structure
A causal set C with partial order ≺ satisfying:
1. **Reflexive**: x ≺ x
2. **Antisymmetric**: x ≺ y ≺ x ⇒ x = y
3. **Transitive**: x ≺ y ≺ z ⇒ x ≺ z
4. **Local finiteness**: {y | x ≺ y ≺ z} is finite

The slogan: **"The continuum is dead; long live the causet!"**

### Cosmological Implications
- Spacetime discreteness provides natural UV cutoff → no singularity
- Lorentz invariance preserved (Poisson sprinkling, not lattice)
- Can recover GR at large scales (via the Benincasa-Dowker action)
- **Classical Sequential Growth dynamics**: Causal sets grow one element at a time with quantum probabilities

### Open Problems
- How to recover full Lorentzian geometry from a causal set (the "Hauptvermutung" conjecture)
- Quantum dynamics not fully developed (CSG is classical)
- Matter incorporation is challenging

---

## IV. Hartle-Hawking No-Boundary Proposal (1983)

### The Idea
The universe has **no boundary in time** — like the North Pole of Earth. You can't go "north of the North Pole." Similarly, you can't go "before the Big Bang" because time loses meaning.

### How It Works
1. Time is treated as imaginary near the beginning (Wick rotation, t → iτ)
2. The universe's wave function is computed via a path integral over all compact 4-dimensional geometries
3. The dominant contribution comes from a 4D "ball" geometry — like a sphere but 4-dimensional
4. Real time ("Lorentzian" signature) emerges only after this quantum phase

### The Wave Function of the Universe
```
Ψ[h_ij] = ∫ D[g] e^{-S_E[g]}
```
where the integral is over all compact Euclidean 4-geometries with boundary h_ij.

### Key Consequences
- **No initial singularity**: The universe "nucleates" from nothing
- **No boundary condition**: The only boundary is the present — and there is no "before"
- **Predicts inflation**: The no-boundary wave function favors inflationary histories
- **Prediction of low CMB power at large scales** (possibly seen by Planck)

### Criticisms
- The path integral may be ill-defined mathematically
- Requires imaginary time — physically unclear what this means
- The "nothing" it nucleates from is still a quantum state
- Only works for specific matter content (requiring a positive cosmological constant)

---

## V. Comparative Summary

| Theory | Origin Story | Avoids Singularity? | Background Independent? | Testability |
|--------|-------------|-------------------|----------------------|-------------|
| **LQC** | Quantum bounce from discrete geometry | ✅ Yes | ✅ Yes | Medium (CMB features) |
| **String Cosmology** | Brane collisions / string gas → BB | ⚠️ Sometimes | ❌ No (fixed background in most models) | Low (energy scales too high) |
| **Causal Sets** | Discrete causal structure → continuum | ✅ Yes | ✅ Yes | Low-Medium (numerical simulations) |
| **Hartle-Hawking** | Universe tunnels from "nothing" | ✅ No beginning | ⚠️ Semi-classical | Low (hard to test empirically) |
| **Asymptotic Safety** | Gravity is renormalizable at high energies | ✅ Yes | ❌ No | Low |

## Open Questions for Our Project
1. Can we combine LQC's bounce with causal set discreteness for a more fundamental model?
2. What is the **physical meaning** of Hartle-Hawking's "imaginary time" — can we reinterpret it?
3. Can quantum gravity provide a **natural inflaton** — a field that emerges from the quantum geometry itself?
4. How can we test quantum gravity cosmologically? What observables distinguish these theories?
5. Is there a common mathematical structure underlying all these approaches (e.g., a universal pre-geometric phase)?
