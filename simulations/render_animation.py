"""
Render a video animation of the cyclic universe with PBH accumulation.
Shows: scale factor oscillation, bounce, PBH count growing across cycles.
Saves as both MP4 and GIF.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cyclic_pbh import simulate_cycle


def generate_frame_data(n_cycles=30):
    """Generate data for each frame of the animation."""
    all_pbhs = None
    frames = []

    for cycle in range(1, n_cycles + 1):
        all_pbhs, data, ek = simulate_cycle(cycle, all_pbhs)

        # Time array for this cycle
        t = data.get("t", np.linspace(-1200, 100, 1000))
        a = data.get("a", np.linspace(0.5, 1.0, 1000))

        frames.append({
            "cycle": cycle,
            "time": t,
            "scale_factor": a,
            "n_pbhs": len(all_pbhs),
            "total_mass": np.sum(all_pbhs),
            "avg_mass": np.mean(all_pbhs) if len(all_pbhs) > 0 else 0,
            "max_mass": np.max(all_pbhs) if len(all_pbhs) > 0 else 0,
            "masses": all_pbhs.copy() if len(all_pbhs) > 0 else np.array([0]),
        })

        if cycle % 5 == 0:
            print(f"  Generated cycle {cycle}/{n_cycles}")

    return frames


def create_animation(frames, filename="cyclic_universe.mp4"):
    """Create MP4 animation of cyclic universe."""
    fig = plt.figure(figsize=(14, 8))
    gs = fig.add_gridspec(3, 2, hspace=0.3, wspace=0.3)

    ax1 = fig.add_subplot(gs[0, :])  # Scale factor
    ax2 = fig.add_subplot(gs[1, 0])  # PBH count
    ax3 = fig.add_subplot(gs[1, 1])  # Total mass
    ax4 = fig.add_subplot(gs[2, 0])  # Mass histogram
    ax5 = fig.add_subplot(gs[2, 1])  # Max BH mass

    # Pre-compute accumulated data
    cycles = [f["cycle"] for f in frames]
    n_pbhs = [f["n_pbhs"] for f in frames]
    masses = [f["total_mass"] for f in frames]
    max_masses = [f["max_mass"] for f in frames]

    def animate(frame_idx):
        f = frames[frame_idx]

        # Clear all axes
        for ax in [ax1, ax2, ax3, ax4, ax5]:
            ax.clear()

        # 1. Scale factor vs time (current cycle)
        t = f["time"]
        a = f["scale_factor"]
        ax1.plot(t, a, 'b-', lw=2)
        ax1.axvline(0, color='r', ls='--', alpha=0.5, label='Bounce')
        idx = np.argmin(a)
        ax1.plot(t[idx], a[idx], 'ro', ms=8)
        ax1.set_ylabel("Scale factor a(t)")
        ax1.set_xlabel("Time")
        ax1.set_title(f"Cycle {f['cycle']} - Universe Evolution")
        ax1.legend()
        ax1.grid(alpha=0.3)

        # 2. PBH count across cycles
        ax2.plot(cycles[:frame_idx+1], n_pbhs[:frame_idx+1], 'g-', lw=2)
        ax2.scatter(cycles[frame_idx], n_pbhs[frame_idx], c='red', s=50)
        ax2.set_ylabel("Number of PBHs")
        ax2.set_xlabel("Cycle")
        ax2.set_title("PBH Accumulation")
        ax2.grid(alpha=0.3)

        # 3. Total PBH mass across cycles
        ax3.plot(cycles[:frame_idx+1], masses[:frame_idx+1], 'm-', lw=2)
        ax3.scatter(cycles[frame_idx], masses[frame_idx], c='red', s=50)
        ax3.set_ylabel("Total Mass (M_sun)")
        ax3.set_xlabel("Cycle")
        ax3.set_title("Total PBH Mass Growth")
        ax3.grid(alpha=0.3)

        # 4. PBH mass histogram
        if len(f["masses"]) > 1:
            ax4.hist(np.log10(f["masses"][f["masses"] > 0]), bins=20,
                     color='orange', alpha=0.7, edgecolor='black')
            ax4.set_xlabel("log10(Mass) [M_sun]")
            ax4.set_ylabel("Count")
            ax4.set_title(f"PBH Mass Distribution ({f['n_pbhs']} BHs)")
        else:
            ax4.text(0.5, 0.5, "No PBHs yet", ha='center', va='center',
                     transform=ax4.transAxes)

        # 5. Max BH mass across cycles
        ax5.plot(cycles[:frame_idx+1], max_masses[:frame_idx+1], 'r-', lw=2)
        ax5.scatter(cycles[frame_idx], max_masses[frame_idx], c='blue', s=50)
        ax5.set_ylabel("Max Mass (M_sun)")
        ax5.set_xlabel("Cycle")
        ax5.set_title("Largest PBH Growth")
        ax5.grid(alpha=0.3)
        if max_masses[frame_idx] > 0:
            ax5.set_yscale('log')

        plt.suptitle(f"Cyclic Universe - Cycle {f['cycle']} - {f['n_pbhs']} PBHs",
                     fontsize=14, fontweight='bold')

    print("  Rendering animation...")
    ani = animation.FuncAnimation(fig, animate, frames=len(frames),
                                  interval=500, repeat=True)

    # Save as GIF (Pillow backend, no ffmpeg needed)
    gif_file = filename.replace('.mp4', '.gif')
    print(f"  Saving {gif_file}...")
    ani.save(gif_file, writer='pillow', fps=2, dpi=100)
    print(f"  Saved: {gif_file}")

    # Try MP4 if ffmpeg available
    try:
        print(f"  Saving {filename}...")
        ani.save(filename, writer='ffmpeg', fps=2, dpi=100)
        print(f"  Saved: {filename}")
    except Exception as e:
        print(f"  MP4 not available (ffmpeg not found), GIF saved instead.")
        print(f"  To get MP4: install ffmpeg or use online converter.")

    plt.close()
    return gif_file


if __name__ == "__main__":
    print("Generating cyclic universe animation...")
    print("=" * 55)

    frames = generate_frame_data(n_cycles=20)
    print(f"\nGenerated {len(frames)} cycles of data")

    gif = create_animation(frames, "cyclic_universe.mp4")
    print(f"\nAnimation saved. File size:")
    size = os.path.getsize(gif)
    print(f"  {gif}: {size/1024:.0f} KB")
