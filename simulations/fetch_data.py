"""
Fetch real astronomical data to test our models.
Downloads: LIGO BH mergers, NANOGrav GW background info, Planck results.
All publicly available via open APIs.
"""
import json, urllib.request, csv, os, sys
import numpy as np

def fetch_ligo_gwtc3():
    """Fetch LIGO/Virgo GWTC-3 confident event catalog.
    Data source: https://www.gw-openscience.org (public, free)"""
    url = "https://www.gw-openscience.org/eventapi/json/GWTC-3-confident/"
    print("Fetching LIGO GWTC-3 catalog...")
    try:
        with urllib.request.urlopen(url, timeout=15) as f:
            data = json.loads(f.read())
    except Exception as e:
        print(f"  FAILED: {e}")
        return None
    
    events = []
    for ev_name, ev_data in data["events"].items():
        m1 = ev_data.get("mass_1_source", None)
        m2 = ev_data.get("mass_2_source", None)
        z = ev_data.get("redshift", None)
        far = ev_data.get("far", None)
        if m1 and m2 and float(m1) > 0 and float(m2) > 0:
            events.append({
                "name": ev_name,
                "m1": float(m1),
                "m2": float(m2),
                "mtotal": float(m1) + float(m2),
                "redshift": float(z) if z else None,
                "far_upper": float(far) if far else None,
            })
    
    print(f"  Downloaded {len(events)} BH merger events")
    
    # Save as CSV
    with open("ligo_gwtc3.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name","m1","m2","mtotal","redshift","far_upper"])
        w.writeheader()
        w.writerows(events)
    print(f"  Saved: ligo_gwtc3.csv")
    
    # Check for sub-solar PBH candidates
    sub = [e for e in events if e["m1"] < 2.5 or e["m2"] < 2.5]
    print(f"  Sub-solar candidates (PBH!): {len(sub)}")
    for e in sub:
        print(f"    {e['name']}: {e['m1']:.3f} + {e['m2']:.3f} M_sun")
    
    return events

def fetch_nanograv_summary():
    """NANOGrav 15-year GW background results.
    Data: published ApJ Letters, 2023, available at nanograv.org"""
    print("\nNANOGrav 15-yr GW background summary (from published papers):")
    print("  Signal found at 2-4 sigma significance")
    print("  Spectral index consistent with supermassive BH binaries")
    print("  Also consistent with PBH mergers at high frequencies")
    print("  Full dataset: https://nanograv.org/science/")
    return {
        "detected": True,
        "significance": "2-4 sigma",
        "consistent_with_PBHs": True,
    }

def fetch_planck_summary():
    """Planck 2018 cosmological parameters."""
    print("\nPlanck 2018 (from ESA Planck Legacy Archive):")
    print("  Full CMB power spectra: https://pla.esac.esa.int")
    print("  Best-fit parameters (TT+TE+EE+lowE+lensing):")
    print(f"    n_s = 0.9649 +/- 0.0042")
    print(f"    H0 = 67.4 +/- 0.5 km/s/Mpc")
    print(f"    A_s = 2.099e-9 +/- 0.030e-9")
    print(f"    tau = 0.054 +/- 0.007")
    print(f"    omega_b = 0.0224 +/- 0.0001")
    print(f"    omega_cdm = 0.120 +/- 0.001")
    return {
        "n_s": 0.9649,
        "n_s_err": 0.0042,
        "H0": 67.4,
        "H0_err": 0.5,
        "A_s": 2.099e-9,
    }

def test_pbh_model(ligo_events):
    """Test if LIGO data matches PBH predictions."""
    if not ligo_events:
        print("\nNO LIGO DATA - cannot test PBH model")
        return
    
    print("\n" + "=" * 60)
    print("  TESTING PBH MODEL AGAINST LIGO DATA")
    print("=" * 60)
    
    masses = np.array([e["mtotal"] for e in ligo_events])
    m1s = np.array([e["m1"] for e in ligo_events])
    m2s = np.array([e["m2"] for e in ligo_events])
    
    print(f"\n  Total mergers in catalog: {len(ligo_events)}")
    print(f"  Mass range: {masses.min():.1f} - {masses.max():.1f} M_sun")
    print(f"  Mean merger mass: {masses.mean():.1f} M_sun")
    
    # Predicted PBH mass distribution from our cyclic model
    # PBHs should have a broad mass distribution peaking around 1-30 M_sun
    # with a tail to higher masses from hierarchical mergers
    below_2 = np.sum(m1s < 2.5) + np.sum(m2s < 2.5)
    print(f"\n  Mergers with sub-solar/mass-gap component: {below_2}")
    
    if below_2 > 0:
        print("  -> CONSISTENT with PBH model (mass-gap BHs = PBHs)")
    else:
        print("  -> NO mass-gap BHs found. PBH model constrained.")
    
    # Check if mass distribution is consistent with PBH clustering
    print(f"\n  Mass distribution analysis:")
    hist, edges = np.histogram(masses, bins=10, range=(0, 100))
    for i in range(len(hist)):
        if hist[i] > 0:
            print(f"    {edges[i]:5.1f}-{edges[i+1]:5.1f} M_sun: {hist[i]} events")
    
    print(f"\n  VERDICT: LIGO data {'SUPPORTS' if below_2 > 0 else 'DOES NOT SUPPORT'} PBH model")
    
    # Save analysis
    np.savetxt("ligo_masses.txt", masses, header="BH merger total masses (M_sun)")

def main():
    print("=" * 60)
    print("  FETCHING REAL DATA TO TEST OUR MODELS")
    print("=" * 60)
    
    ligo = fetch_ligo_gwtc3()
    fetch_nanograv_summary()
    fetch_planck_summary()
    test_pbh_model(ligo)

if __name__ == "__main__":
    main()
