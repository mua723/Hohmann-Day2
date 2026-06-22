import math

# Gravitational parameter of central body (Earth example: μ = GM)
MU = 398600.4418  # km³/s²

def hohmann_delta_v(r1, r2):
    """
    Calculate total delta-v for Hohmann transfer
    r1: radius of initial circular orbit (km)
    r2: radius of target circular orbit (km)
    return: dv1, dv2, total_dv
    """
    # Initial orbit circular velocity
    v1 = math.sqrt(MU / r1)
    # Target orbit circular velocity
    v2 = math.sqrt(MU / r2)
    
    # Semi-major axis of elliptical transfer orbit
    a_trans = (r1 + r2) / 2
    # Velocity at periapsis of transfer orbit (first burn speed)
    v_trans_peri = math.sqrt(MU * (2 / r1 - 1 / a_trans))
    # Velocity at apoapsis of transfer orbit (second burn speed)
    v_trans_apo = math.sqrt(MU * (2 / r2 - 1 / a_trans))

    # Two velocity increments
    dv1 = v_trans_peri - v1
    dv2 = v2 - v_trans_apo
    total_dv = abs(dv1) + abs(dv2)

    return round(dv1, 4), round(dv2, 4), round(total_dv, 4)

# Test case: LEO to GEO
if __name__ == "__main__":
    r_leo = 6371 + 200    # Earth radius + 200km altitude
    r_geo = 6371 + 35786  # Geostationary orbit radius

    dv1, dv2, total = hohmann_delta_v(r_leo, r_geo)
    print(f"First burn Δv: {dv1} km/s")
    print(f"Second burn Δv: {dv2} km/s")
    print(f"Total fuel cost Δv: {total} km/s")