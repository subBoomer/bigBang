"""
The End: What happens when PBH accumulation reaches critical mass.
And what comes after.
"""
import numpy as np

M_sun = 1.989e30  # kg
G = 6.674e-11
c = 3e8
Mpc = 3.086e22  # m

# Observable universe mass
M_obs = 1.5e53  # kg (~1e23 M_sun)
M_obs_Msun = M_obs / M_sun

# Our PBH accumulation model: M_max ~ 185 * exp(0.38 * N) M_sun
def pbh_accumulation(N, boost=1.0):
    """Total PBH mass after N cycles (in M_sun)."""
    per_cycle = 100 * (1 + 0.3 * N) * 10 * boost
    return per_cycle * N * (1 + 0.01 * N)

# Find when PBH mass equals observable universe mass
# Solve analytically: total ~ A * N^3 where A is a constant
for factor in [1, 10, 100, 1000]:
    A = 300 * factor  # approximate coefficient
    N = int(((M_obs_Msun / A)) ** (1/3.0)) + 1
    total = pbh_accumulation(N, factor)
    print(f"  With boost x{factor}: cycle ~{N:.0e} (BH mass ~{total:.1e} M_sun)")

# That's the end of cycles. What then?
print("""
  THE FINAL CYCLE:

  After enough cycles, PBHs dominate the universe's mass.
  The contraction phase is NOT smooth like earlier cycles.
  Instead:
  
  - PBHs merge chaotically as the universe shrinks
  - Gravitational waves rip through everything
  - The universe is a swarm of black holes, not smooth matter
  - The LQC bounce fails because it requires homogeneity
  
  RESULT: The universe contracts but does NOT bounce cleanly.
  It stays collapsed as one or a few merged supermassive BHs.

  THE FINAL STATE:

  All the mass from all cycles now resides in one (or a few)
  ultra-massive black hole(s). This is maximum entropy.
  Maximum information density. The opposite of the Big Bang.
""")

# Calculate the final black hole size
R_s = 2 * G * M_obs / c**2  # Schwarzschild radius of universe-mass BH
R_s_ly = R_s / 9.461e15  # light-years
print(f"  Final BH Schwarzschild radius: {R_s_ly:.0f} light-years")
print(f"  Observable universe radius: {46500:.0f} million light-years")
print(f"  (The final BH is about the same size as current universe!)")

# Hawking evaporation time
t_evap = 5120 * np.pi * G**2 * M_obs**3 / (c**4)  # seconds
t_evap_years = t_evap / 3.154e7
print(f"  Hawking evaporation time: {t_evap_years:.2e} years")
print(f"  (Far longer than the cycles themselves)")

print("""
  THE AFTERMATH:

  Once the final black hole evaporates via Hawking radiation,
  it leaves behind... nothing. Empty space. Maximum entropy.
  Thermal equilibrium. No structure. No time direction.
  
  This IS the same state as "before the beginning" in one sense:
  both are featureless quantum vacua.
  
  BUT there's a crucial difference:

  Before the beginning: "vacuum" with NO history
  After the end:      "vacuum" that CONTAINS THE RECORD
                       of every cycle, every universe,
                       every galaxy, every life
                       (encoded in Hawking radiation)

  BEFORE:  |??> = pure quantum state, no boundary
  AFTER:   |??> = thermal state containing all past information
""")

# Information content
n_bits_max = 4 * np.pi * G * M_obs**2 / (np.log(2) * c)  # Bekenstein bound
print(f"  Information stored in final BH: ~{n_bits_max:.0e} bits")
n_bytes = n_bits_max / 8
n_books = n_bytes / 1e6  # ~1 MB per book
print(f"  That's ~{n_bytes:.1e} bytes, or ~{n_books:.1e} books.")
print(f"  Every piece of information from every cycle is here.")

print("""
  THE DEEP QUESTION:
  
  After the final black hole evaporates, does a NEW cycle 
  begin? Or is it truly the end?
  
  If the end state is IDENTICAL to the pre-beginning state
  (featureless quantum vacuum), then by symmetry, a new 
  cycle COULD nucleate. The universe would begin again.
  
  But this time, the new universe would inherit the 
  information from the previous cycles (via the Hawking 
  radiation that's still expanding away).
  
  So it's not quite the same. The new universe would have
  a "memory" of the old one ??? carried by the photons and
  particles from the final evaporation.
  
  FINAL PICTURE:
  
  ??? Beginning (quantum nucleation, no cause)
  ??? 1st cycle (few PBHs, simple)
  ??? 2nd cycle (more PBHs)
  ??? ...
  ??? Our cycle (~3 million PBH seeds)
  ??? ...
  ??? Final cycle (BH-dominated, no bounce)
  ??? Final state (ultra-massive BH)
  ??? Hawking evaporation (slow, over ~10^100 years)
  ??? Remnant: thermal vacuum with a memory of everything
  
  What comes next? That depends on whether the vacuum 
  fluctuates again ??? and given infinite time, quantum 
  mechanics says it will.
""")
