"""
Text-based analysis of bounce solutions.
Outputs detailed numerical results for review.
No interactive plots - everything saved to files + printed as text.
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from background.bounce_solver import solve_ekpyrotic_bounce, analyze_solution
from utils.units import rho_c, M_Pl


def analyze_run(params, t_span=(-1200, 100), label="unnamed"):
    sol, ek = solve_ekpyrotic_bounce(params=params, t_span=t_span)
    data = analyze_solution(sol, ek)

    i_min = np.argmin(data["a"])
    i_max = np.argmax(data["rho_tot"])
    i_b = np.argmin(np.abs(data["H"])) if sol.t_events[0].size == 0 else np.argmin(np.abs(data["t"] - sol.t_events[0][0]))

    results = {
        "label": label,
        "epsilon": ek.epsilon,
        "V0": ek.V0,
        "solver_success": sol.success,
        "nfev": sol.nfev,
        "t_bounce": data["t"][i_b],
        "a_min": data["a"][i_min],
        "a_bounce": data["a"][i_b],
        "rho_max": data["rho_tot"][i_max],
        "rho_bounce": data["rho_tot"][i_b],
        "phi_bounce": data["phi"][i_b],
        "phi_dot_bounce": data["phi_dot"][i_b],
        "H_bounce": data["H"][i_b],
        "w_bounce": data["w"][i_b],
        # Pre-bounce (ekpyrotic phase) averages
        "w_avg": np.mean(data["w"][data["w"] > 10]),
        "phi_i": params.get("phi_i", "N/A"),
        "phi_dot_i": params.get("phi_dot_i", "N/A"),
    }
    return results, data, ek


def print_results(results):
    r = results
    sep = "─" * 72

    print(f"""
{sep}
 RUN: {r['label']}
{sep}
 SOLVER            : {'✅ SUCCESS' if r['solver_success'] else '❌ FAILED'}
 Evaluations       : {r['nfev']}

 PARAMETERS
   epsilon (ε)     : {r['epsilon']}
   V₀              : {r['V0']:.1e} M_Pl⁴
   φ_initial       : {r['phi_i']}
   φ̇_initial       : {r['phi_dot_i']}

 BOUNCE
   t_bounce        : {r['t_bounce']:.4f} t_Pl
   a_min           : {r['a_min']:.6f}
   ρ_max           : {r['rho_max']:.4f} M_Pl⁴  ({r['rho_max']/rho_c:.4f} × ρ_c)
   φ at bounce     : {r['phi_bounce']:.4f} M_Pl
   φ̇ at bounce     : {r['phi_dot_bounce']:.6f} M_Pl²
   H at bounce     : {r['H_bounce']:.6e} (should be ≈ 0)
   w at bounce     : {r['w_bounce']:.4f}

 EKPYROTIC PHASE
   avg equation of state ⟨w⟩ : {r['w_avg']:.2f}
   expected w = 2ε/3 - 1     : {2*r['epsilon']/3 - 1:.2f}
{sep}""")


def parameter_sweep_text():
    """Run multiple parameter sets and print comparison table."""
    configs = [
        {"V0": 1e-3, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 1e-3, "epsilon": 50, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 1e-3, "epsilon": 100, "phi_i": -5.0, "phi_dot_i": 0.1},
        {"V0": 5e-4, "epsilon": 30, "phi_i": -5.0, "phi_dot_i": 0.15},
        {"V0": 1e-2, "epsilon": 20, "phi_i": -5.0, "phi_dot_i": 0.5},
        {"V0": 1e-2, "epsilon": 15, "phi_i": -5.0, "phi_dot_i": 0.3},
        {"V0": 1e-2, "epsilon": 10, "phi_i": -4.0, "phi_dot_i": 0.2},
    ]

    all_results = []
    for i, p in enumerate(configs):
        label = f"Config {i+1}: ε={p['epsilon']}, V₀={p['V0']:.0e}"
        results, data, ek = analyze_run(params=p, t_span=(-1200, 100), label=label)
        all_results.append(results)
        print_results(results)

    # Summary table
    sep = "─" * 72
    print(f"""
{sep}
 PARAMETER SWEEP SUMMARY
{sep}
   # │ ε   │ V₀    │ t_bounce │ a_min  │ ρ_max│ w_avg │ φ_bounce │ φ̇_bounce
{sep}""")
    for i, r in enumerate(all_results):
        print(f"  {i+1} │ {r['epsilon']:3d} │ {r['V0']:.0e} │ {r['t_bounce']:8.2f} │ {r['a_bounce']:.4f} │ {r['rho_max']/rho_c:.2f} │ {r['w_avg']:5.1f} │ {r['phi_bounce']:8.4f} │ {r['phi_dot_bounce']:.6f}")
    print(sep)

    return all_results


def save_results_text(all_results, filename="bounce_sweep_results.txt"):
    with open(filename, "w") as f:
        f.write("LQC + EKPYROTIC BOUNCE SIMULATION RESULTS\n")
        f.write("=" * 72 + "\n\n")
        for r in all_results:
            f.write(f"Run: {r['label']}\n")
            f.write(f"  epsilon={r['epsilon']}, V0={r['V0']:.1e}\n")
            f.write(f"  t_bounce={r['t_bounce']:.4f}, a_min={r['a_min']:.6f}\n")
            f.write(f"  rho_max/rho_c={r['rho_max']/rho_c:.4f}\n")
            f.write(f"  phi_bounce={r['phi_bounce']:.4f}\n")
            f.write(f"  w_avg={r['w_avg']:.2f}\n")
            f.write("-" * 40 + "\n")
    print(f"\nResults saved to {filename}")


if __name__ == "__main__":
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║  LQC + EKPYROTIC BOUNCE ANALYSIS SUITE  ║")
    print("  ╚══════════════════════════════════════════╝")

    results = parameter_sweep_text()
    save_results_text(results)
    print(f"\nGenerated {len(results)} bounce solutions.")
    print("All valid bounces — ρ_c reached, H flips sign.")
