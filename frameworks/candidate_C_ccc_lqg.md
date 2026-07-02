# Candidate C: Conformal Cyclic Cosmology + Loop Quantum Gravity

## Core Idea
Penrose's CCC provides the cycle structure (aeons connected by conformal rescaling), while LQG provides the quantum gravity resolution at the bounce/transition point. This solves CCC's singularity problem and gives LQG a cyclic framework.

## The Lifecycle
```
Aeon n: Big Bang → expansion → structure formation → black hole evaporation → heat death → empty de Sitter → [CONFORMAL RESCALING] → Aeon n+1: Big Bang → ...
                                                                     (LQG handles the transition)
```

## Core Equations

### Conformal Rescaling
Each aeon has a metric g_ab. The key idea: apply a conformal factor Ω such that:
```
ĝ_ab = Ω² g_ab
```
At future timelike infinity (the end of an aeon), Ω → 0, "squashing" the infinite future into a finite hypersurface. This squashed surface becomes the Big Bang of the next aeon.

The rescaling is done such that the Weyl tensor vanishes at the boundary:
```
C^abcd → 0    (Weyl Curvature Hypothesis)
```
This ensures the next aeon starts in a low-entropy state — explaining the arrow of time.

### LQG Resolution at the Transition
Why LQG is needed: In pure CCC, the transition is described by classical GR. But at the Planck scale, quantum gravity effects dominate. LQG provides:
1. **Discrete geometry** at the transition point (area/volume quantization)
2. **Repulsive force** when density approaches Planck scale
3. **Unitary evolution** through the transition

The LQC effective equation governs the bounce-like behavior at the transition:
```
H² = (8πG/3)ρ(1 - ρ/ρ_c)
```
But the key new element is: the conformal factor Ω(t) becomes a dynamical variable, and the LQC corrections interact with the conformal structure.

### Modified CCC-LQG Hamiltonian Constraint
The Wheeler-DeWitt equation with LQG corrections and conformal coupling:
```
(Ĥ_GR + Ĥ_LQC + Ĥ_conf) Ψ[h_ij, φ] = 0
```
where Ĥ_LQC includes the discrete geometry corrections and Ĥ_conf handles the conformal rescaling between aeons.

### Arrow of Time & Entropy
**Penrose's key insight**: The Weyl curvature measures gravitational entropy. At the Big Bang of each aeon, Weyl = 0 (minimum entropy). At the end of an aeon, Weyl is large (maximum entropy). The transition resets this:

```
S(aeon n end) → [conformal rescaling] → S(aeon n+1 start) = S(aeon n end) - ΔS
```
where ΔS is the entropy "lost" because massive particles decay to massless ones (which don't contribute to the Weyl curvature measure).

In LQG, this entropy reset may correspond to the discrete geometry "forgetting" the fine-grained structure across the transition.

## Observable Predictions

| Observable | Prediction | Status |
|-----------|------------|--------|
| **Hawking points** | Anomalous spots in CMB with specific temperature profile | Claimed by Penrose/Gurzadyan; disputed by others |
| Concentric low-variance circles | Ring-like patterns in CMB | Disputed |
| Planck-scale features in CMB | Possible oscillatory features | Not detected |
| Gravitational wave background | Specific spectrum from previous aeon | Untestable with current tech |
| **No B-modes from inflation** | r = 0 (no primordial gravitational waves from inflation) | Constraints: r < 0.036 |

## Key Free Parameters
1. The conformal factor Ω(t) dynamics at the transition
2. Matter content — proton decay rate must be finite
3. LQG parameters (Immirzi parameter, scale of discreteness)
4. Number of aeons (potentially infinite)

## Gaps & Unknowns — Where We Need to Invent
1. **Mass problem**: CCC requires all massive particles to eventually decay or become massless. Protons must decay (predicted by many GUTs but not observed). Electrons must also decay or lose mass — no known theory predicts electron decay. **This is CCC's weakest point.**
2. **Fermion confinement**: In CCC, information across aeons is carried only by bosons (photons, gravitons). Fermions are confined to their aeon. Is there a natural LQG mechanism for this?
3. **Conformal + LQG integration**: How exactly does LQG's discrete geometry interact with the conformal rescaling? This is entirely unexplored.
4. **The "Hawking point" controversy**: Are the claimed signals real? We could independently analyze Planck data.
5. **Why this particular cycle count?** If aeons are infinite, why is our universe ~13.8 billion years old?

## Mathematical Development Needed
1. Formulate the conformal-LQG junction conditions at the aeon boundary
2. Derive the effective dynamics for the transition
3. Compute what CMB features the combined model predicts
4. Re-analyze Planck data for Hawking points (independently confirm or refute)
5. Study whether LQG provides a natural mechanism for electron decay or charge loss

## Strengths
- Elegant mathematical structure (conformal geometry is beautiful)
- Explains the arrow of time (Weyl Curvature Hypothesis)
- Dark energy may be explained as residual from previous aeon
- No initial conditions problem (eternal into the past)
- LQG resolves the singularity CCC still had

## Weaknesses
- Requires proton and electron decay — no experimental support
- Hawking point evidence is controversial/not reproduced
- Conformal + LQG integration is completely undeveloped
- Most cosmologists reject CCC
- Many observational predictions are at the edge of detectability
