"""Independent synthetic detector commissioning; this stream never samples a clock pair."""
import json
from pathlib import Path

import numpy as np

SEED = 220020
ISSUED = 1_000_000


def main():
    rng = np.random.Generator(np.random.PCG64(SEED))
    observed = rng.binomial(ISSUED, 0.98, size=2)
    calibration = {
        "type": "synthetic isolated calibration; detection of known test events",
        "algorithm": "NumPy PCG64, binomial, order A then B",
        "seed": SEED,
        "issued_per_endpoint": ISSUED,
        "detected_A": int(observed[0]),
        "detected_B": int(observed[1]),
        "truth_in_commissioning_generator": 0.98,
        "conditional_response": "independent, settings and true outcomes share an endpoint efficiency",
        "sign_flip_probability_structurally_fixed": 0,
    }
    Path("calibration.json").write_text(json.dumps(calibration, indent=2) + "\n")


if __name__ == "__main__":
    main()
