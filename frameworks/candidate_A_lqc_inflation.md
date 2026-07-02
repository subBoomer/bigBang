# Candidate A: LQC Bounce + Inflation

## Core Idea
A contracting universe reaches Planck density → quantum geometry causes a bounce → the bounce naturally feeds into an inflationary phase → inflation ends → standard hot Big Bang.

## The Lifecycle
```
Contracting Universe → [Planck Density] → QUANTUM BOUNCE → Inflation → Reheating → ΛCDM → ...
                                         (repulsive quantum gravity)
```

## Core Equations

### Modified Friedmann Equation (LQC Effective Dynamics)
The key equation that replaces the standard Friedmann equation:
```
H² = (8πG/3)ρ(1 - ρ/ρ_c)
```
where ρ_c ≈ 0.41 × ρ_Planck ≈ 4.2 × 10^93 g/cm³ is the critical density.

### Modified Raychaudhuri Equation
```
ȧ/a = -(4πG/3)(ρ + 3p)[1 - 2ρ/ρ_c] - (4πG/3)ρ²/ρ_c
```

**Behavior**:
- At low densities (ρ << ρ_c): recovers standard GR
- At ρ = ρ_c/2: H² reaches maximum
- At ρ = ρ_c: H = 0 → bounce point
- For ρ > ρ_c: H² < 0 (forbidden) → universe cannot exceed ρ_c

### Bounce Conditions
At the bounce:
- a_bounce = a_min (scale factor at minimum)
- ρ = ρ_c
- H = 0 (expansion stops, reverses)
- The bounce occurs regardless of matter content

### Post-Bounce: Inflation Trigger
After the bounce, the universe emerges with:
- A smooth, homogeneous patch (the bounce naturally produces this)
- The inflaton field is displaced from its minimum → slow-roll inflation begins
- After ~60 e-folds, the inflaton reaches the minimum → reheating

### The Inflationary Phase
Standard slow-roll equations:
```
3Hφ̇ = -V'(φ)        (slow-roll equation of motion)
ε = M_P²(V'/V)²/2    (slow-roll parameter, must be < 1)
η = M_P²V''/V        (second slow-roll parameter)
n_s = 1 - 6ε + 2η    (spectral index)
r = 16ε              (tensor-to-scalar ratio)
```

## Observable Predictions

| Observable | Prediction | Current Constraint |
|-----------|------------|-------------------|
| Spectral index n_s | ~0.964-0.970 (depends on inflaton potential) | 0.9649 ± 0.0042 (Planck) |
| Tensor-to-scalar ratio r | Depends on bounce + inflation details | r < 0.036 (BICEP/Keck) |
| Non-Gaussianity f_NL | Small, similar to standard inflation | f_NL = -0.9 ± 5.1 (Planck) |
| Bounce features in CMB | Possible oscillatory features in power spectrum | Not detected yet |
| Running of spectral index | Slightly negative | dn_s/dlnk = -0.0045 ± 0.0067 |

## Key Free Parameters
1. Inflaton potential V(φ) — which one?
2. Initial conditions for the inflaton after the bounce
3. Duration of inflation (how many e-folds?)
4. Matter content of the contracting branch

## Gaps & Unknowns — Where We Need to Invent
1. **Why does inflation start after the bounce?** The bounce naturally produces a smooth patch, but why does the inflaton field have the right initial conditions?
2. **What is the inflaton?** We need to either: (a) derive it from LQG, or (b) invent a natural mechanism
3. **Memory across the bounce**: How much information about the pre-bounce universe survives? (There are constraints from the uncertainty principle)
4. **The measure problem**: If the cycle repeats, how do we compute probabilities?

## Mathematical Development Needed
1. Solve the effective Friedmann equation for the full bounce + inflation trajectory
2. Track scalar perturbations through the bounce (use gauge-invariant Mukhanov-Sasaki variables)
3. Compute the primordial power spectrum P_s(k) for the full history
4. Compare with Planck data using MCMC

## Strengths
- Well-understood components
- Bounce resolves singularity; inflation explains observations
- Unitary evolution across bounce
- Natural smooth patch for inflation to start

## Weaknesses
- Still needs inflaton (hand-picked)
- "Why inflation?" question remains
- Two separate mechanisms (bounce + inflation) — may be less elegant
- Many free parameters
