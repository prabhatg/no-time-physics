"""Agent B · PROBE-0001 · sealed apparatus, electrical readers.

Latent cells, in the order shared with Agent A's evaluator: (+,0), (-,0), (+,1), (-,1)
  port '+' = bright, '-' = dark; recoil 0 = source still at m = J, 1 = recoiled.
Recorded cell index = 3*row + col, rows bright, dark, missing; cols no_recoil, one_recoil, missing.

Unlike the nominal LAW-0001 readers these are NOT conditionally independent:
  * a common-cause dropout loses both records on the same issue
  * the port reader misses more often when the source recoiled
  * the recoil reader misses slightly more often behind a dark-port record
  * a dark-port record raises the recoil false-positive rate (electrical cross-talk)
The truth values live only in the hidden settings; the public record is the
commissioning table on independent truth labels.
"""
import numpy as np

LATENT = [("+", 0), ("-", 0), ("+", 1), ("-", 1)]


def response_matrix(t):
    """9x4 conditional table P(recorded | latent) from the truth dictionary t."""
    table = np.zeros((9, 4))
    for col, (port, recoil) in enumerate(LATENT):
        true_row = 0 if port == "+" else 1
        table[8, col] += t["common_dropout"]
        live = 1.0 - t["common_dropout"]
        p_miss = t["port_miss_given_recoil"][recoil]
        flip = t["port_flip_bright_to_dark"] if port == "+" else t["port_flip_dark_to_bright"]
        for row, p_row in ((true_row, (1 - p_miss) * (1 - flip)), (1 - true_row, (1 - p_miss) * flip), (2, p_miss)):
            r_miss = t["recoil_miss_given_port_record"][row]
            if recoil == 1:
                p_one = 1.0 - t["recoil_false_negative"]
            else:
                p_one = t["recoil_false_positive"] + (t["crosstalk_dark_to_recoil"] if row == 1 else 0.0)
            table[3 * row + 0, col] += live * p_row * (1 - r_miss) * (1 - p_one)
            table[3 * row + 1, col] += live * p_row * (1 - r_miss) * p_one
            table[3 * row + 2, col] += live * p_row * r_miss
    assert np.allclose(table.sum(axis=0), 1.0)
    return table


def record(latent_cells, table, rng):
    """Draw one recorded cell (0..8) per issued trial from its latent cell (0..3)."""
    cumulative = np.cumsum(table, axis=0).T  # (4, 9)
    draws = rng.random(latent_cells.shape[0])
    return (draws[:, None] > cumulative[latent_cells]).sum(axis=1).clip(max=8).astype(np.int8)


def sample_latent(probabilities, rng):
    """probabilities: (n, 4) rows summing to one, in LATENT order."""
    cumulative = np.cumsum(probabilities, axis=1)
    draws = rng.random(probabilities.shape[0]) * cumulative[:, -1]
    return (draws[:, None] > cumulative).sum(axis=1).clip(max=3).astype(np.int8)
