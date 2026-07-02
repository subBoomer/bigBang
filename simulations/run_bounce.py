"""
Runner script for the LQC + Ekpyrotic bounce simulation.
Solves the background evolution and produces analysis plots.
"""
import os
import sys
import numpy as np
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from background.bounce_solver import solve_ekpyrotic_bounce, analyze_solution, print_bounce_parameters
from utils.units import rho_c


def run_single():
    """Run a single bounce simulation with working parameters."""
    print("Solving LQC + Ekpyrotic bounce...")
    sol, ekpyrotic = solve_ekpyrotic_bounce(
        params={
            "V0": 1e-3,
            "epsilon": 20,
            "phi_i": -5.0,
            "phi_dot_i": 0.1,
            "a_i": 1.0,
            "rho_r_i": 0.0,
        },
        t_span=(-1200, 100),
    )

    print_bounce_parameters(sol, ekpyrotic)
    return sol, ekpyrotic


def run_parameter_sweep():
    """Run simulations with different parameters and compare."""
    params_list = [
        {"label": "eps=20, V0=1e-3", "V0": 1e-3, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"label": "eps=50, V0=1e-3", "V0": 1e-3, "epsilon": 50, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"label": "eps=20, V0=1e-2", "V0": 1e-2, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.5},
    ]

    results = []
    for p in params_list:
        label = p.pop("label")
        print(f"\nRunning {label}...")
        sol, ekpyrotic = solve_ekpyrotic_bounce(params=p, t_span=(-1200, 100))
        results.append((label, sol, ekpyrotic))

    return results


def main():
    print("=" * 60)
    print("LQC + EKPYROTIC BOUNCE SIMULATOR")
    print("=" * 60)

    sol, ekpyrotic = run_single()

    # Plot
    from utils.plotting import plot_background_evolution, plot_phase_space

    plot_background_evolution(sol, ekpyrotic, save="bounce_evolution.png")
    plot_phase_space(sol, ekpyrotic, save="bounce_phase_space.png")

    print("\nPlots saved: bounce_evolution.png, bounce_phase_space.png")

    # Parameter sweep
    print("\nRunning parameter sweep...")
    results = run_parameter_sweep()
    for label, s, e in results:
        print(f"\n--- {label} ---")
        print_bounce_parameters(s, e)

    from utils.plotting import plot_multirun_comparison
    plot_multirun_comparison(results, save="bounce_comparison.png")
    print("\nComparison plot saved: bounce_comparison.png")
    print("\nDone!")


if __name__ == "__main__":
    main()
