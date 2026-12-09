"""Emit the signed ideal wall impulse and energy-transfer ledger for LAW-0025."""
import argparse
import json
import math
from pathlib import Path

GRAVITY = 9.80665
APEX = .060
FLOOR_SPEED = 2.0
PERIOD = math.sqrt(8 * APEX / GRAVITY)
ROUTES = {
    "II": (1, 1.12, .88, 1.12, .88, 1.12, .88, 1),
    "III": (1, 1.12, 1.12, .88, .88, .88, 1.12, 1),
}


def ledger(route):
    stretches = ROUTES[route]
    velocities = []
    for stretch in stretches:
        duration = stretch * PERIOD
        vz = GRAVITY * duration / 2
        vx = math.sqrt(FLOOR_SPEED**2 - vz**2)
        velocities.append((vx, vz, duration))
    contacts = []
    time = position = 0.0
    for index in range(7):
        vx_in, vz_in, duration = velocities[index]
        time += duration
        position += vx_in * duration
        vx_out, vz_out, _ = velocities[index + 1]
        contacts.append({
            "contact": index + 1,
            "time_s": time,
            "position_m": position,
            "neutron_dpx_per_mass_m_s": vx_out - vx_in,
            "neutron_dpz_per_mass_m_s": vz_out + vz_in,
            "neutron_dKx_per_mass_J_kg": (vx_out**2 - vx_in**2) / 2,
            "neutron_dKz_per_mass_J_kg": (vz_out**2 - vz_in**2) / 2,
        })
    return {
        "contacts": contacts,
        "total_internal_wall_impulse_per_mass_m_s": [
            sum(row["neutron_dpx_per_mass_m_s"] for row in contacts),
            sum(row["neutron_dpz_per_mass_m_s"] for row in contacts),
        ],
        "total_internal_wall_specific_work_J_kg": sum(
            row["neutron_dKx_per_mass_J_kg"] + row["neutron_dKz_per_mass_J_kg"]
            for row in contacts
        ),
    }


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path)
args = parser.parse_args()
rendered = json.dumps({route: ledger(route) for route in ROUTES}, sort_keys=True, indent=2) + "\n"
if args.output:
    args.output.write_text(rendered)
else:
    print(rendered, end="")
