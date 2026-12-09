"""LAW-0017 apparatus: route two recorded marks, then run two finite local races.

Only the physical settings are inputs here. No forecast file or predictor code
is read. Each death is an individual event in competition with transport.
"""
import argparse
import json
from pathlib import Path

import numpy as np


ISSUED_PAIRS = 1_200_000
SEED = 170033
BATCH_PAIRS = 20_000
ARMS = ("straight", "cross", "random")
GATES = 3


def run_pair_batch(rng, size):
    # Both rotors leave a durable mark before any routing randomization.
    marks = (rng.random((size, 2)) < 4 / 5).astype(np.int8)
    arm = rng.integers(0, 3, size=size, dtype=np.int8)
    crossed = (arm == 1)
    random_arm = (arm == 2)
    crossed[random_arm] = rng.integers(0, 2, size=int(random_arm.sum())).astype(bool)
    commands = marks.copy()
    commands[crossed] = marks[crossed, ::-1]
    if not np.array_equal(commands.sum(axis=1), marks.sum(axis=1)):
        raise RuntimeError("lost or duplicated command in relay")

    # The two newly armed receivers are distinct from the two marked rotors.
    # Gated transport (A) advances one stage; decay (D) removes the D channel.
    # A live stage samples its first label from the A/D race. If it is D,
    # the subsequent label at that stage must be A. A dead stage always advances.
    live = np.ones((size, 2), dtype=bool)
    transport_weight = np.where(commands == 1, 2.0, 0.5)
    decay_weight = 1 / 9
    death_gate = np.zeros_like(commands)
    for gate in range(1, GATES + 1):
        active = np.flatnonzero(live)
        weights = transport_weight.flat[active]
        first_label = rng.random(active.size) * (weights + decay_weight)
        died = active[first_label >= weights]
        live.flat[died] = False
        death_gate.flat[died] = gate

    # A missed capture suppresses only the endpoint readout, after the race.
    missed = (rng.random((size, 2)) < 0.02)
    readout = np.where(missed, 2, live.astype(np.int8))
    fields = (arm, crossed, marks[:, 0], marks[:, 1], readout[:, 0], readout[:, 1])
    cell_shape = (3, 2, 2, 2, 3, 3)
    indices = np.ravel_multi_index(fields, cell_shape)
    cells = np.bincount(indices, minlength=int(np.prod(cell_shape))).reshape(cell_shape)
    observed = (arm.repeat(2), commands.ravel(), death_gate.ravel(), missed.ravel())
    ledger_shape = (3, 2, GATES + 1, 2)
    indices = np.ravel_multi_index(observed, ledger_shape)
    ledger = np.bincount(indices, minlength=int(np.prod(ledger_shape))).reshape(ledger_shape)
    return cells, ledger


def acquire():
    rng = np.random.Generator(np.random.PCG64(SEED))
    cells = np.zeros((3, 2, 2, 2, 3, 3), dtype=np.int64)
    terminal = np.zeros((3, 2, GATES + 1, 2), dtype=np.int64)
    for start in range(0, ISSUED_PAIRS, BATCH_PAIRS):
        collected, ledger = run_pair_batch(rng, min(BATCH_PAIRS, ISSUED_PAIRS - start))
        cells += collected
        terminal += ledger

    if cells.sum() != ISSUED_PAIRS or terminal.sum() != 2 * ISSUED_PAIRS:
        raise RuntimeError("issued denominator mismatch")
    rows = []
    for a, c, x1, x2, y1, y2 in np.ndindex(cells.shape):
        # Structural zeros are retained for all feasible settings.
        if (a == 0 and c == 1) or (a == 1 and c == 0):
            if np.any(cells[a, c]):
                raise RuntimeError("fixed arm routing mismatch")
            continue
        rows.append([ARMS[a], c, x1, x2, y1, y2, int(cells[a, c, x1, x2, y1, y2])])

    per_arm = {}
    for index, name in enumerate(ARMS):
        arm_cells = cells[index]
        arm_ledger = terminal[index]
        pairs = int(arm_cells.sum())
        observed_marks_plus = int(arm_cells[:, 1].sum() + arm_cells[:, :, 1].sum())
        applied_plus = int(arm_ledger[1].sum())
        readout_losses = int(arm_cells[:, :, :, 2, :].sum() + arm_cells[:, :, :, :, 2].sum())
        emitted = int(arm_ledger[:, 1:, :].sum())
        emitted_and_detected_dead = int(arm_ledger[:, 1:, 0].sum())
        missed_dead = int(arm_ledger[:, 1:, 1].sum())
        if (observed_marks_plus != applied_plus or readout_losses != arm_ledger[:, :, 1].sum()
                or emitted != emitted_and_detected_dead + missed_dead):
            raise RuntimeError("terminal ledger did not reconcile")
        per_arm[name] = {
            "assigned_pairs": pairs,
            "plus_marks_latched": observed_marks_plus,
            "minus_marks_latched": 2 * pairs - observed_marks_plus,
            "plus_commands_delivered": applied_plus,
            "minus_commands_delivered": 2 * pairs - applied_plus,
            "actual_crossed_pairs": int(arm_cells[1].sum()),
            "newly_armed_receivers": 2 * pairs,
            "completed_transport_steps": GATES * 2 * pairs,
            "emitted_decay_quanta": emitted,
            "source_energy_change_in_decay_quanta": -emitted,
            "capture_attempts": 2 * pairs,
            "captured_live": int(arm_ledger[:, 0, 0].sum()),
            "captured_dead": emitted_and_detected_dead,
            "missed_live": int(arm_ledger[:, 0, 1].sum()),
            "missed_dead": missed_dead,
            "missing_one_endpoint_pairs": int(readout_losses - 2 * arm_cells[:, :, :, 2, 2].sum()),
            "missing_both_endpoints_pairs": int(arm_cells[:, :, :, 2, 2].sum()),
            "terminal_by_command_death_gate_loss": arm_ledger.tolist(),
        }
    return {
        "issued_pairs": ISSUED_PAIRS, "seed": SEED, "cells": rows,
        "ledger": {
            "numpy_version": np.__version__,
            "rng": "numpy.Generator(PCG64), pair batches in issue order",
            "batch_pairs": BATCH_PAIRS,
            "terminal_axes": ["delivered command (0 minus,1 plus)",
                              "true death gate (0 survived; 1,2,3 died)",
                              "endpoint missing (0 recorded,1 lost)"],
            "units": {"energy": "one emitted quantum epsilon_d per simulated death",
                      "transport": "completed stage events",
                      "rotor": "signed recorded marks",
                      "capture": "endpoint read attempts"},
            "by_arm": per_arm,
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("raw.json"))
    args = parser.parse_args()
    args.out.write_text(json.dumps(acquire(), indent=2, allow_nan=False) + "\n")
