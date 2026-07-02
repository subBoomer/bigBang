import numpy as np
import matplotlib.pyplot as plt
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from background.bounce_solver import analyze_solution


def plot_background_evolution(sol, ekpyrotic, figsize=(14, 10), save=None):
    """Plot key background quantities vs time."""
    data = analyze_solution(sol, ekpyrotic)
    t = data["t"]

    fig, axes = plt.subplots(3, 2, figsize=figsize)

    # Scale factor
    ax = axes[0, 0]
    ax.plot(t, data["a"], "b-", lw=2)
    ax.axvline(0, color="gray", ls="--", alpha=0.5)
    ax.set_ylabel("Scale factor a(t)")
    ax.set_xlabel("Time (t_Pl)")
    ax.set_yscale("log")
    ax.grid(alpha=0.3)

    # Hubble parameter
    ax = axes[0, 1]
    ax.plot(t, data["H"], "r-", lw=2)
    ax.axhline(0, color="gray", ls="--", alpha=0.5)
    ax.axvline(0, color="gray", ls="--", alpha=0.5)
    ax.set_ylabel("H(t)")
    ax.set_xlabel("Time (t_Pl)")
    ax.grid(alpha=0.3)

    # Density
    ax = axes[1, 0]
    ax.plot(t, data["rho_tot"], "k-", lw=2, label="Total")
    ax.plot(t, data["rho_phi"], "g--", lw=1.5, label="Field")
    ax.plot(t, data["rho_r"], "orange", ls=":", lw=1.5, label="Radiation")
    ax.axhline(0.41, color="red", ls="--", alpha=0.5, label="rho_c (LQC)")
    ax.set_ylabel("Density (M_Pl^4)")
    ax.set_xlabel("Time (t_Pl)")
    ax.set_yscale("log")
    ax.legend()
    ax.grid(alpha=0.3)

    # Equation of state w
    ax = axes[1, 1]
    ax.plot(t, data["w"], "m-", lw=2)
    ax.axhline(0, color="gray", ls="--", alpha=0.5)
    ax.axhline(1/3, color="orange", ls="--", alpha=0.5, label="radiation")
    ax.axhline(-1, color="blue", ls="--", alpha=0.5, label="de Sitter")
    ax.set_ylabel("w(t)")
    ax.set_xlabel("Time (t_Pl)")
    ax.set_ylim(-2, 50)
    ax.legend()
    ax.grid(alpha=0.3)

    # Scalar field
    ax = axes[2, 0]
    ax.plot(t, data["phi"], "g-", lw=2)
    ax.axvline(0, color="gray", ls="--", alpha=0.5)
    ax.set_ylabel("phi(t)")
    ax.set_xlabel("Time (t_Pl)")
    ax.grid(alpha=0.3)

    # Field velocity
    ax = axes[2, 1]
    ax.plot(t, data["phi_dot"], "c-", lw=2)
    ax.axhline(0, color="gray", ls="--", alpha=0.5)
    ax.axvline(0, color="gray", ls="--", alpha=0.5)
    ax.set_ylabel("phi_dot(t)")
    ax.set_xlabel("Time (t_Pl)")
    ax.grid(alpha=0.3)

    plt.tight_layout()
    if save:
        plt.savefig(save, dpi=150)
    plt.show()


def plot_phase_space(sol, ekpyrotic, figsize=(8, 6), save=None):
    """Phase space portrait (phi vs phi_dot)."""
    data = analyze_solution(sol, ekpyrotic)

    fig, ax = plt.subplots(figsize=figsize)
    t = data["t"]

    # Color by time
    sc = ax.scatter(data["phi"], data["phi_dot"], c=t, cmap="viridis",
                    s=5, alpha=0.8)
    ax.plot(data["phi"][0], data["phi_dot"][0], "ro", markersize=8, label="Start")
    bounce_idx = np.argmin(np.abs(data["H"]))
    ax.plot(data["phi"][bounce_idx], data["phi_dot"][bounce_idx], "r*", markersize=15, label="Bounce")

    ax.set_xlabel("phi (M_Pl)")
    ax.set_ylabel("phi_dot (M_Pl^2)")
    ax.set_title("Phase Space: LQC + Ekpyrotic")
    plt.colorbar(sc, label="Time (t_Pl)")
    ax.legend()
    ax.grid(alpha=0.3)

    if save:
        plt.savefig(save, dpi=150)
    plt.show()


def plot_multirun_comparison(results, figsize=(12, 8), save=None):
    """
    Compare multiple runs with different parameters.
    results: list of (label, sol, ekpyrotic) tuples.
    """
    fig, axes = plt.subplots(2, 2, figsize=figsize)

    for label, sol, ekpyrotic in results:
        data = analyze_solution(sol, ekpyrotic)

        axes[0, 0].plot(data["t"], data["a"], lw=2, label=label)
        axes[0, 1].plot(data["t"], data["H"], lw=2, label=label)
        axes[1, 0].plot(data["t"], data["rho_tot"], lw=2, label=label)
        axes[1, 1].plot(data["t"], data["phi"], lw=2, label=label)

    for ax in axes.flat:
        ax.axvline(0, color="gray", ls="--", alpha=0.3)
        ax.grid(alpha=0.3)
        ax.legend(fontsize=8)

    axes[0, 0].set_ylabel("a(t)")
    axes[0, 1].set_ylabel("H(t)")
    axes[1, 0].set_ylabel("rho(t)")
    axes[1, 1].set_ylabel("phi(t)")
    for ax in axes[1, :]:
        ax.set_xlabel("Time (t_Pl)")
    axes[1, 0].set_yscale("log")

    plt.tight_layout()
    if save:
        plt.savefig(save, dpi=150)
    plt.show()
