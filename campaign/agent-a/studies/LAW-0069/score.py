"""Score frozen carrier predictions after the continuum target file is opened."""

import argparse
import json
from pathlib import Path

CHANNELS = ("phase_delta", "hazard_delta", "plus_x", "minus_x", "odd")
TOLERANCES = dict(zip(CHANNELS, [0.03, 0.03, 0.03, 0.03, 0.05], strict=True))


def relative(delta, target):
    return abs(delta / target) if target else abs(delta)


def check_bypass(bypass):
    even, odd = bypass["even"], bypass["odd"]
    physical = [even + odd, even - odd]
    rival = [even, even]
    shared_readout = [value + odd for value in rival]
    directional_bias = [odd, -odd]
    biased_readout = [v + shift for v, shift in zip(rival, directional_bias, strict=True)]
    clocks = (bypass["phase_delta"], bypass["hazard_delta"])
    return {
        "physical": physical,
        "zero_current_rival": rival,
        "matched_clocks": clocks,
        "shared_reference_offset": odd,
        "directional_reference_offsets": directional_bias,
        "one_way_exact_match": shared_readout[0] == physical[0],
        "reciprocity_separates": physical[0] - physical[1] != shared_readout[0] - shared_readout[1],
        "direction_odd_drift_restores_collision": biased_readout == physical,
    }


def score(predictions, vault):
    grids = predictions["grids"]
    primary, coarse = grids["0.5"]["cases"], grids["1"]["cases"]
    if primary.keys() != coarse.keys() or primary.keys() != vault["targets"].keys():
        raise ValueError("Case IDs differ between issued and frozen data")
    result = {}
    for key, target in vault["targets"].items():
        frozen = primary[key]
        signal = target["signal"]
        is_control = target["current_control"]
        errors = {name: relative(frozen[name] - signal[name], signal[name]) for name in CHANNELS}
        refinements = {name: relative(frozen[name] - coarse[key][name], signal[name]) for name in CHANNELS}
        limits = {**TOLERANCES, "odd": 1e-12 if is_control else TOLERANCES["odd"]}
        ledger = frozen["ledger"]
        result[key] = {
            "errors": errors,
            "refinement": refinements,
            "passes": {name: value <= limits[name] for name, value in errors.items()},
            "energy_only_odd_rejected": not is_control and relative(-signal["odd"], signal["odd"]) > limits["odd"],
            "source_ledger_ok": ledger["energy"] == target["energy"]
            and ledger["momentum"] == [0, 0, 0] and ledger["max_vertex_flow"] == 0
            and ledger["angular_momentum_z"] == target["angular_momentum_z"],
            "survival_error": relative(frozen["survival"] - signal["survival"], signal["survival"]),
            "counterstream": is_control,
        }
    pairs = []
    for group in vault["groups"]:
        cw, ccw = primary[group["-1"]], primary[group["1"]]
        cw_source, ccw_source = cw["ledger"], ccw["ledger"]
        parity_residual = max(abs(cw[name] - ccw[name]) for name in ("phase_delta", "hazard_delta", "even"))
        parity_residual = max(parity_residual, abs(cw["odd"] + ccw["odd"]),
                              abs(cw["plus_x"] - ccw["minus_x"]), abs(cw["minus_x"] - ccw["plus_x"]))
        pair = {
            "members": [group["-1"], group["1"]],
            "exact_energy_map": cw_source["energy_map"] == ccw_source["energy_map"],
            "current_map_negates": cw_source["current_map"] == ccw_source["negated_current_map"],
            "angular_momentum_negates": cw_source["angular_momentum_z"] == -ccw_source["angular_momentum_z"] != 0,
            "support_load_unchanged": cw_source["support_vertex_impulses"] == ccw_source["support_vertex_impulses"],
            "max_absolute_parity_residual": parity_residual,
        }
        if "0" in group:
            neutral = primary[group["0"]]
            pair["counterstream_matches_even"] = (
                neutral["ledger"]["energy_map"] == cw_source["energy_map"]
                and max(abs(neutral[name] - cw[name]) for name in ("phase_delta", "hazard_delta", "even")) <= 1e-12
                and abs(neutral["odd"]) <= 1e-12
            )
        if "bypass" in group:
            pair["bypass"] = check_bypass(group["bypass"])
        pairs.append(pair)

    circulating = [row for row in result.values() if not row["counterstream"]]
    controls = [row for row in result.values() if row["counterstream"]]
    bypasses = [pair["bypass"] for pair in pairs if "bypass" in pair]
    summary = {
        "circulating": len(circulating),
        "counterstreams": len(controls),
        "circulating_passes": {name: sum(row["passes"][name] for row in circulating) for name in CHANNELS},
        "max_circulating_error": {name: max(row["errors"][name] for row in circulating) for name in CHANNELS},
        "max_survival_error": max(row["survival_error"] for row in result.values()),
        "max_refinement": {name: max(row["refinement"][name] for row in result.values()) for name in CHANNELS},
        "energy_only_odd_rejections": sum(row["energy_only_odd_rejected"] for row in circulating),
        "counterstream_joint_passes": sum(all(row["passes"].values()) for row in controls),
        "ledger_passes": sum(row["source_ledger_ok"] for row in result.values()),
        "exact_reversal_pairs": sum(pair["exact_energy_map"] and pair["current_map_negates"]
                                    and pair["angular_momentum_negates"] and pair["support_load_unchanged"]
                                    for pair in pairs),
        "max_absolute_parity_residual": max(pair["max_absolute_parity_residual"] for pair in pairs),
        "counterstreams_match_even": sum(pair.get("counterstream_matches_even", False) for pair in pairs),
        "bypass_passes": sum(row["one_way_exact_match"] and row["reciprocity_separates"]
                             and row["direction_odd_drift_restores_collision"] for row in bypasses),
        "max_quadrature_change": max(target["quadrature_change"] for target in vault["targets"].values()),
        "kernel_audits": {pitch: g["kernel"] for pitch, g in grids.items()},
        "record_order_matches": {pitch: g["order_matches"] for pitch, g in grids.items()},
    }
    summary["registered_pass"] = (
        len(circulating) == 96 and len(controls) == 8
        and all(value == 96 for value in summary["circulating_passes"].values())
        and summary["energy_only_odd_rejections"] == 96 and summary["counterstream_joint_passes"] == 8
        and summary["ledger_passes"] == 104 and summary["exact_reversal_pairs"] == len(pairs) == 48
        and summary["max_absolute_parity_residual"] <= 1e-12 and summary["counterstreams_match_even"] == 8
        and summary["bypass_passes"] == len(bypasses) == 16 and summary["max_quadrature_change"] <= 1e-10
        and max(summary["max_refinement"].values()) <= 0.08
        and all(value == 104 for value in summary["record_order_matches"].values())
        and all(max(audit["max_site_residual"], abs(audit["outward_flux"] - 1)) <= 1e-10
                for audit in summary["kernel_audits"].values())
    )
    return {"summary": summary, "cases": result, "pairs": pairs}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("frozen", type=Path)
    parser.add_argument("vault", type=Path)
    parser.add_argument("result", type=Path)
    args = parser.parse_args()
    output = score(json.loads(args.frozen.read_text()), json.loads(args.vault.read_text()))
    with args.result.open("x") as destination:
        json.dump(output, destination, sort_keys=True, indent=2, allow_nan=False)
        destination.write("\n")
    print(json.dumps(output["summary"], sort_keys=True, indent=2))
