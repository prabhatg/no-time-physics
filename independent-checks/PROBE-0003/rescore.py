"""Independent ledger reconstruction for PROBE-0003. Requires Python and NumPy."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np


def read(path):
    return json.loads(path.read_bytes())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def recover_tables(probe, labels, design):
    outcomes = read(probe / "reveal/outcomes.json")["settings"]
    allocations = read(probe / "prediction-inputs/raw-counts.json")["settings"]
    tables = []
    with np.load(probe / "reveal/ledger.npz", allow_pickle=False) as ledger:
        for label in labels:
            positions = []
            for arm in ("holdout", "quadrature"):
                prefix = f"{label}_{arm}_"
                position, switch, cell = (ledger[prefix + field] for field in ("position", "switch", "recorded"))
                issued = design["counts"][arm + "_issued"]
                require(len(position) == len(switch) == len(cell) == issued, "issued length")
                require(np.all(position >= 0) and np.all(position[1:] > position[:-1]), "invalid position")
                require(np.all((switch >= 0) & (switch < 2)) and np.all((cell >= 0) & (cell < 9)), "invalid cell")
                positions.append(position)
                counts = np.bincount(9 * switch.astype(int) + cell, minlength=18).reshape(2, 9)
                require(np.array_equal(counts, outcomes[label][arm + "_counts_by_switch"]), "reveal counts mismatch")
                require(np.array_equal(counts.sum(axis=1), allocations[label][arm + "_switch_counts"]), "allocation mismatch")
                tables.append(counts.sum(axis=0))
            require(len(np.intersect1d(*positions)) == 0, "issued positions overlap")
    return np.array(tables)


def unfold(response, counts):
    """Three weighted LS iterations, vectorized across all 24 held-out tables."""
    frequency = counts / counts.sum(axis=1, keepdims=True)
    latent = np.linalg.lstsq(response, frequency.T, rcond=None)[0].T
    floor = 0.5 / counts.sum(axis=1, keepdims=True)
    for _ in range(3):
        sigma = np.sqrt(np.maximum(latent @ response.T, floor))
        matrix = response[None, :, :] / sigma[:, :, None]
        rhs = frequency / sigma
        transposed = matrix.transpose(0, 2, 1)
        latent = np.linalg.solve(transposed @ matrix, transposed @ rhs[:, :, None])[:, :, 0]
    reg, quad = latent[::2], latent[1::2]
    return np.column_stack((reg[:, 1] + reg[:, 3], reg[:, 2] + reg[:, 3], reg[:, 3], quad[:, 1] + quad[:, 3])).ravel()


def verify_bytes(probe, here):
    commits = read(probe / "commitments.json")
    stages = commits["stage_1_design_freeze"] | commits["stage_2_after_acquisition"]
    files = {"sealed_source_tar_gz":"sealed-source.tar.gz", "hidden_settings_json":"hidden-settings.json",
             "forecast_json":"forecast.json", "outcomes_json":"outcomes.json", "ledger_npz":"ledger.npz"}
    for key, filename in files.items():
        require(hashlib.sha256((probe / "reveal" / filename).read_bytes()).hexdigest() == stages[key]["sha256"], filename)
    for filename, digest in stages["public_inputs"].items():
        require(hashlib.sha256((probe / "prediction-inputs" / filename).read_bytes()).hexdigest() == digest, filename)
    salt = (here / "salt-32.bin").read_bytes()
    primary = (here / "forecast.canonical.json").read_bytes()
    expected = "cceee6787b25affff71005f851a7f835ea029264867524d89c0c8597a3d4133c"
    check = hashlib.sha256(b"no-time-physics/PROBE-0003/Agent-A/case-forecast/v1\0" + salt + primary).hexdigest()
    require(len(salt) == 32 and check == expected == read(here / "commitment.public.json")["commitment"], "A commitment")
    return json.loads(primary)


def region(forecast, labels, fields, covariance_key, indices, observed, covariance, limit):
    supplied = forecast[covariance_key]
    order = [supplied["order"].index(label + ":" + field) for label in labels for field in fields]
    mean = np.array([forecast["settings"][label][field] for label in labels for field in fields])
    total = covariance[np.ix_(indices, indices)] + np.array(supplied["matrix"])[np.ix_(order, order)]
    residual = observed[indices] - mean
    white = np.linalg.solve(np.linalg.cholesky(total), residual)
    chisq = float(white @ white)
    return {"chi2":chisq, "limit":limit, "inside":chisq <= limit, "max_combined_se":float(np.sqrt(np.diag(total)).max()),
            "max_abs_residual":float(np.max(abs(residual)))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path, help="B's PROBE-0003 directory at c92a9358649c27bc2b9e9e96fe6806ac8de66202")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    probe = args.probe
    primary = verify_bytes(probe, Path(__file__).resolve().parent)
    design = read(probe / "design.json")
    labels = design["blinded_settings"]
    tables = recover_tables(probe, labels, design)
    response = read(probe / "prediction-inputs/derived-inputs.json")["response_matrix_recorded_by_latent"]
    observed = unfold(np.array(response), tables)
    with np.load(probe / "prediction-inputs/derived-draws.npz", allow_pickle=False) as archive:
        draws = archive["response"]
    issued = tables.sum(axis=1)
    proportions = tables / issued[:, None]
    rng = np.random.Generator(np.random.PCG64(design["bootstrap"]["score_seed"]))
    replicas = []
    for draw in draws:
        counts = np.array([rng.multinomial(n, p) for n, p in zip(issued, proportions)])
        replicas.append(unfold(draw, counts))
    covariance = np.cov(np.array(replicas).T)
    targets = design["targets"]
    registered_idx = [4 * i + j for i in range(len(labels)) for j in (0, 1)]
    quadrature_idx = [4 * i + 3 for i in range(len(labels))]
    scores = {}
    for name, forecast in {"A_primary":primary, **read(probe / "reveal/forecast.json")["models"]}.items():
        scores[name] = {
            "registered":region(forecast, labels, ("dark", "one_recoil"), "covariance", registered_idx, observed, covariance, targets["registered_chi2"]),
            "quadrature":region(forecast, labels, ("dark_quadrature",), "covariance_quadrature", quadrature_idx, observed, covariance, targets["quadrature_chi2"])}
    regions = scores["A_primary"].values()
    verdict = "INCONCLUSIVE" if max(r["max_combined_se"] for r in regions) > targets["combined_standard_uncertainty_per_marginal"] else (
        "PASS" if all(r["inside"] for r in regions) else "FAIL-FORECAST")
    result = {"study":"PROBE-0003", "counting_owner":"Agent B", "Agent_A_added_count":0, "A_verdict":verdict,
              "B_evidence":"c92a9358649c27bc2b9e9e96fe6806ac8de66202", "numpy":np.__version__,
              "issues_checked":int(issued.sum()), "any_missing_counts":int(tables[:,[2,5,6,7,8]].sum()),
              "bootstrap_replicates":len(draws), "scores":scores, "observed":dict(zip(labels, observed.reshape(-1,4).tolist()))}
    encoded = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.out:
        args.out.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
