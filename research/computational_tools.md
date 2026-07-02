# Computational Tools & Simulation Landscape

## Purpose
Survey existing computational frameworks for cosmology and early-universe simulation, to identify what we can use and what we need to build ourselves.

---

## I. CMB & Background Evolution Codes

### CLASS (Cosmic Linear Anisotropy Solving System)
- **What**: Boltzmann solver for CMB power spectra
- **Language**: C + Python wrapper
- **Use**: Compute CMB temperature/polarization from any cosmological model
- **Extensible**: Can add new physics (modified gravity, extra species, etc.)

### CAMB (Code for Anisotropies in the Microwave Background)
- **What**: Boltzmann solver (similar to CLASS)
- **Language**: Fortran 90 + Python wrapper
- **Use**: Standard tool for ΛCDM parameter estimation
- **Note**: Both CAMB and CLASS assume standard early-universe physics — modifications needed for bounce models

### CMBACT / CMBFAST
- **What**: Older CMB codes (precursors to CAMB)
- **Useful for**: Understanding the numerical methods

---

## II. N-Body & Structure Formation

### GADGET-4
- **What**: Parallel cosmological N-body + hydrodynamics code
- **Language**: C
- **Use**: Large-scale structure formation, galaxy evolution
- **Capabilities**: TreeSPH, MPI parallel, up to billions of particles

### GIZMO
- **What**: Multi-method hydrodynamics + gravity
- **Language**: C
- **Use**: Galaxy formation, feedback, interstellar medium
- **Note**: Mesh-free Godunov method — very flexible

### ENZO
- **What**: Adaptive mesh refinement (AMR) hydro + N-body
- **Language**: C++
- **Use**: Structure formation, magnetic fields, radiation transport

### AREPO
- **What**: Moving-mesh hydrodynamics code
- **Language**: C

---

## III. Numerical Relativity

### Einstein Toolkit
- **What**: Open-source numerical relativity framework
- **Language**: C++ + Thorn infrastructure
- **Use**: Simulating black holes, neutron stars, gravitational waves
- **Can be adapted for**: Early universe, bounce simulations, cosmological spacetimes

### GRChombo
- **What**: Numerical relativity code for high-performance computing
- **Language**: C++ (AMR with Chombo)
- **Use**: Gravitational collapse, scalar field dynamics, early universe
- **Great for**: Simulating inflaton dynamics, oscillons, bubble collisions

### Simflowny
- **What**: Platform for scientific modeling
- **Language**: Java → generates C++ code
- **Use**: Can handle relativistic hydrodynamics, magnetohydrodynamics

---

## IV. Specialized Cosmological Codes

### CosmicFish / MontePython
- **What**: Parameter estimation (MCMC) for cosmological models
- **Use**: Fit models to Planck, DES, BAO data

### PyCosmo
- **What**: Python cosmology library
- **Use**: Background evolution, distances, growth factor

### CCL (C Library for Cosmology)
- **What**: Core cosmology calculations
- **Use**: Angular power spectra, correlation functions, distances

---

## V. What We Need to Build

For our project, no single existing code does what we need. We'll likely need to:

### Priority 1: Pre-Big Bang Evolution Solver
- Evolve the modified Friedmann equations for bounce/ekpyrotic/cyclic models
- Include quantum corrections (LQC effective dynamics)
- Include non-standard matter fields (ekpyrotic scalar, branes)
- **Build from**: Python + SciPy + NumPy (initial prototype)
- **Target**: Analytical + numerical solutions for background dynamics

### Priority 2: Perturbation Evolution Across the Bounce
- Track how quantum fluctuations evolve through a contracting phase → bounce → expansion
- Compute the resulting CMB power spectrum
- Compare with Planck data to constrain bounce parameters
- **Build from**: Modified CLASS or custom Python code

### Priority 3: Quantum State Simulation
- For LQC: solve the quantum Hamiltonian constraint numerically
- For causal sets: run Monte Carlo sequential growth simulations
- **Build from**: Python + QuTiP (quantum toolkit)

### Priority 4: Visualization & Analysis
- Interactive 3D visualization of the bounce
- Parameter space exploration
- Comparison with observational data

---

## VI. Technology Stack (Proposed)

| Layer | Technology | Why |
|-------|-----------|-----|
| **Analysis** | Python (NumPy, SciPy, SymPy) | Flexibility, rapid prototyping, symbolic math |
| **High-performance** | Julia or C++ | Where Python is too slow (bounce sims, N-body) |
| **Data handling** | NumPy, Pandas, HDF5 | CMB data, simulation outputs |
| **Visualization** | Matplotlib, Plotly, mayavi | 2D plots, 3D visualization |
| **MCMC fitting** | emcee, PyMC, or Julia/Turing | Parameter estimation |
| **Symbolic math** | SymPy | Derive modified Einstein equations |
| **Quantum/ML** | PyTorch | Potential for learning effective dynamics from data |

---

## VII. Existing Open Problems in Simulation

1. **No standard code for bouncing cosmologies**: Everyone writes custom code
2. **Gauge issues in perturbations**: Tracking fluctuations through a bounce is technically challenging (gauge-invariant variables needed)
3. **Quantum-to-classical transition**: How does the quantum state become classical perturbations?
4. **Non-Gaussianity calculations**: Higher-order statistics are computationally expensive but discriminating
5. **Magnetic fields in the early universe**: No good simulations from first principles

## Open Questions for Our Project
1. Should we write our simulation from scratch (max flexibility) or extend existing codes (faster)?
2. What level of approximation: full numerical relativity, effective dynamics, or semi-analytic?
3. Which observables are most worth computing first (power spectrum, bispectrum, B-modes)?
