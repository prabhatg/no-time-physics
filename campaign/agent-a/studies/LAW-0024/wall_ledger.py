"""Ideal elastic-deflector impulse/work ledger per neutron mass (strictly illustrative)."""
import json
import math
import apparatus

out = {}
for route in apparatus.SCHEDULES:
    bounces, total_time, _ = apparatus.flight(route)
    walls = []
    for index, (before, after) in enumerate(zip(bounces, bounces[1:]), 1):
        ux0, uz0 = before[3:]
        ux1, uz1 = after[3:]
        # Incoming vertical component is -uz0; "after" stores +uz1.
        walls.append({
            "internal_wall": index, "time_s": after[0], "x_m": after[1],
            "neutron_dpx_per_mass_m_s": ux1-ux0,
            "neutron_dpz_per_mass_m_s": uz1+uz0,
            "neutron_dKx_per_mass_J_kg": .5*(ux1**2-ux0**2),
            "neutron_dKz_per_mass_J_kg": .5*(uz1**2-uz0**2),
        })
    impulse = [math.fsum(w[f"neutron_dp{axis}_per_mass_m_s"] for w in walls)
               for axis in ("x", "z")]
    gravity = -apparatus.G_EARTH * total_time
    delta_v = -bounces[-1][-1] - bounces[0][-1]
    specific_work = math.fsum(w["neutron_dKx_per_mass_J_kg"] + w["neutron_dKz_per_mass_J_kg"]
                              for w in walls)
    if (max(abs(w["neutron_dKx_per_mass_J_kg"] + w["neutron_dKz_per_mass_J_kg"]) for w in walls) > 1e-12
            or abs(impulse[1] + gravity - delta_v) > 1e-12):
        raise ValueError("specific work or impulse imbalance")
    out[route] = {
        "contacts": walls,
        "total_internal_wall_impulse_per_mass_m_s": impulse,
        "gravity_vertical_impulse_per_mass_m_s": gravity,
        "final_incoming_minus_initial_outgoing_vz_m_s": delta_v,
        "total_internal_wall_specific_work_J_kg": specific_work,
    }
print(json.dumps(out, indent=2))
