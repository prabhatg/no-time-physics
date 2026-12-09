"""Structural verifier for Agent A's PROBE-0007 prospective forecast."""
import argparse
import json
from pathlib import Path

import numpy as np


def main():
    p = argparse.ArgumentParser()
    p.add_argument("inputs", type=Path)
    p.add_argument("forecast", type=Path)
    a = p.parse_args()
    inputs = json.loads(a.inputs.read_text())
    f = json.loads(a.forecast.read_text())
    assert f["issued_targets"] == 144
    assert f["forecast_targets"] == 144
    assert len(f["targets_with_one_missing_transit"]) == 9
    assert not f["unforecast_no_usable_transits"]
    expected_missing = []
    for family, sites in inputs["families"].items():
        for site, block in sites.items():
            entry = f["families"][family][site]
            labels = sorted(k for k, v in block["targets"].items() if any(x is not None for x in v["transit"]))
            assert entry["labels"] == labels
            n = len(labels)
            cov = np.asarray(entry["covariance"])
            assert cov.shape == (n, n)
            assert np.allclose(cov, cov.T, atol=1e-18)
            assert np.linalg.eigvalsh(cov).min() > 0
            assert len(entry["x"]) == n
            assert entry["light_call"] in ("slower", "faster", "none")
            expected_missing.extend(k for k, v in block["targets"].items() if sum(x is None for x in v["transit"]) == 1)
    assert sorted(expected_missing) == sorted(f["targets_with_one_missing_transit"])
    assert {s for fam in f["families"].values() for s, e in fam.items() if e["light_call"] == "slower"} == {"W2", "W3", "W5"}
    assert not {s for fam in f["families"].values() for s, e in fam.items() if e["light_call"] == "faster"}
    print("PASS 144 issued and forecast, 9 use two colours; covariance positive definite; calls W2/W3/W5 slower")


if __name__ == "__main__":
    main()
