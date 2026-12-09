"""Extract signed first/second work and negative contributions from issued reset blocks."""
import json
from pathlib import Path

import numpy as np

P = Path(__file__).resolve().parent
up = P / "upstream"
D = json.loads((up / "design.json").read_text())
raw = json.loads((up / "raw.json").read_text())
pub = json.loads((up / "results.json").read_text())
output = {}
for case in ("paired", "shuffled"):
    values = []
    counts = []
    for encoded, count in raw[case]:
        slots = divmod(encoded // 27, 36)
        work = []
        for slot in slots:
            key, output_bit = divmod(slot, 2)
            key, input_bit = divmod(key, 2)
            address = key // 3
            work.append(D["bank_gap_kBT"][address] * (input_bit - output_bit))
        values.append([*work, min(work[1], 0)])
        counts.append(count)
    values, counts = np.array(values), np.array(counts)
    n = int(counts.sum())
    mean = counts @ values / n
    covariance = ((values - mean).T * counts) @ (values - mean) / (n * (n-1))
    assert np.allclose(mean[:2], np.array(pub["readings"][case]["observed"])[[0, 2]], atol=1e-12)
    output[case] = {"issued": n, "means": mean.tolist(), "cov_mean": covariance.tolist(),
                    "negative_work_slot2_issues": int(counts[values[:, 1] < 0].sum())}
(P / "source.json").write_text(json.dumps(output, indent=2) + "\n")
