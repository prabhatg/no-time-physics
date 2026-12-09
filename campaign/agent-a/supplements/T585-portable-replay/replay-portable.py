#!/usr/bin/env python3
"""Replay LAW-0024 with cross-runtime comparisons for derived artifacts."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


DEFAULT_RTOL = 1e-9
DEFAULT_ATOL = 1e-12


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_json(path: Path):
    return json.loads(path.read_text())


def run(args: list[str], cwd: Path) -> bytes:
    environment = {
        **os.environ,
        "OPENBLAS_NUM_THREADS": "1",
        "MPLBACKEND": "Agg",
        "PYTHONDONTWRITEBYTECODE": "1",
    }
    result = subprocess.run(
        args,
        cwd=cwd,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    if result.returncode:
        raise RuntimeError(
            f"command failed with status {result.returncode}: {' '.join(args)}\n"
            + result.stdout.decode(errors="replace")[-4000:]
        )
    return result.stdout


class NumericComparison:
    def __init__(self, rtol: float, atol: float):
        self.rtol = rtol
        self.atol = atol
        self.float_count = 0
        self.max_absolute_error = 0.0
        self.max_relative_error = 0.0

    def compare(self, expected, actual, location: str = "$") -> None:
        if isinstance(expected, bool) or expected is None or isinstance(expected, str):
            if type(actual) is not type(expected) or actual != expected:
                raise AssertionError(f"{location}: {actual!r} != {expected!r}")
            return
        if isinstance(expected, int):
            if type(actual) is not int or actual != expected:
                raise AssertionError(f"{location}: integer {actual!r} != {expected!r}")
            return
        if isinstance(expected, float):
            if not isinstance(actual, (int, float)) or isinstance(actual, bool):
                raise AssertionError(f"{location}: expected a floating-point number")
            if not math.isfinite(expected) or not math.isfinite(float(actual)):
                if float(actual) != expected:
                    raise AssertionError(f"{location}: non-finite values differ")
                return
            actual_float = float(actual)
            absolute = abs(actual_float - expected)
            scale = max(abs(expected), abs(actual_float))
            relative = absolute / scale if scale else 0.0
            self.float_count += 1
            self.max_absolute_error = max(self.max_absolute_error, absolute)
            self.max_relative_error = max(self.max_relative_error, relative)
            if not math.isclose(actual_float, expected, rel_tol=self.rtol, abs_tol=self.atol):
                raise AssertionError(
                    f"{location}: {actual_float:.17g} != {expected:.17g} "
                    f"within rtol={self.rtol:g}, atol={self.atol:g}"
                )
            return
        if isinstance(expected, list):
            if not isinstance(actual, list) or len(actual) != len(expected):
                raise AssertionError(f"{location}: list shape differs")
            for index, (expected_item, actual_item) in enumerate(zip(expected, actual)):
                self.compare(expected_item, actual_item, f"{location}[{index}]")
            return
        if isinstance(expected, dict):
            if not isinstance(actual, dict) or set(actual) != set(expected):
                raise AssertionError(f"{location}: object keys differ")
            for key in expected:
                self.compare(expected[key], actual[key], f"{location}.{key}")
            return
        raise TypeError(f"{location}: unsupported JSON type {type(expected).__name__}")

    def report(self) -> dict:
        return {
            "float_count": self.float_count,
            "max_absolute_error": self.max_absolute_error,
            "max_relative_error": self.max_relative_error,
            "rtol": self.rtol,
            "atol": self.atol,
        }


def compare_exact_json(expected: Path, actual: Path) -> None:
    if load_json(actual) != load_json(expected):
        raise AssertionError(f"JSON content differs: {actual.name}")


def compare_numeric_json(
    expected: Path, actual: Path, rtol: float, atol: float
) -> dict:
    comparison = NumericComparison(rtol, atol)
    comparison.compare(load_json(expected), load_json(actual))
    return comparison.report()


def compare_gzip_payload(expected: Path, actual: Path) -> dict:
    with gzip.open(expected, "rb") as source:
        expected_payload = source.read()
    with gzip.open(actual, "rb") as source:
        actual_payload = source.read()
    if actual_payload != expected_payload:
        raise AssertionError(f"decompressed event stream differs: {actual.name}")
    return {"bytes": len(actual_payload), "sha256": digest(actual_payload)}


def verify_fixture(
    fixture: dict,
    study: Path,
    archive: Path | None,
    payloads: dict,
    regenerated_score: dict,
    rtol: float,
    atol: float,
) -> None:
    if fixture["study"] != "LAW-0024":
        raise AssertionError("fixture names a different study")
    if archive is not None:
        if digest(archive.read_bytes()) != fixture["original_archive"]["sha256"]:
            raise AssertionError("original archive checksum differs")
        if archive.stat().st_size != fixture["original_archive"]["bytes"]:
            raise AssertionError("original archive size differs")
    for name, expected in fixture["gzip_payloads"].items():
        if payloads[name] != expected:
            raise AssertionError(f"fixture mismatch for {name}")
    comparator = NumericComparison(rtol, atol)
    for model, expected in fixture["registered_decisions"].items():
        for check, expected_result in expected.items():
            comparator.compare(
                expected_result,
                regenerated_score[model][check],
                f"$.registered_decisions.{model}.{check}",
            )
    source_checksums = {}
    for line in (study / "SHA256SUMS").read_text().splitlines():
        checksum, name = line.split(maxsplit=1)
        source_checksums[name] = checksum
    if source_checksums["replay.py"] != fixture["original_replay_sha256"]:
        raise AssertionError("original replay checksum differs")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("study", type=Path, help="path to the public LAW-0024 mirror")
    parser.add_argument("--fixture", type=Path)
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--rtol", type=float, default=DEFAULT_RTOL)
    parser.add_argument("--atol", type=float, default=DEFAULT_ATOL)
    arguments = parser.parse_args()

    study = arguments.study.resolve()
    required = [
        "apparatus.py",
        "model.py",
        "forecast.py",
        "score.py",
        "plot.py",
        "reveal.json",
        "verify_apparatus.py",
        "wall_ledger.py",
        "calibrate-provenance.json",
        "SHA256SUMS",
    ]
    missing = [name for name in required if not (study / name).is_file()]
    if missing:
        raise SystemExit("missing study files: " + ", ".join(missing))

    fixture = load_json(arguments.fixture) if arguments.fixture else None
    report = {
        "study": "LAW-0024",
        "status": "PASS",
        "comparison_policy": {
            "gzip": "decompressed bytes must agree exactly",
            "integers_strings_booleans_and_keys": "must agree exactly",
            "floating_point": {"rtol": arguments.rtol, "atol": arguments.atol},
            "figure": "regeneration must produce a nonempty SVG; archived bytes are unchanged",
        },
        "gzip_payloads": {},
        "numeric_json": {},
    }

    with tempfile.TemporaryDirectory(prefix="law0024-portable-") as temporary:
        scratch = Path(temporary)
        for name in required[:-2]:
            shutil.copyfile(study / name, scratch / name)

        reveal_digest = digest((scratch / "reveal.json").read_bytes())
        provenance = load_json(study / "calibrate-provenance.json")
        if reveal_digest != provenance["config_sha256"]:
            raise AssertionError("reveal misses the pre-acquisition commitment")
        report["commitment_sha256"] = reveal_digest

        for mode in ("calibrate", "held"):
            run(
                [sys.executable, "apparatus.py", mode, "reveal.json", "."],
                scratch,
            )
            generated_counts = scratch / f"{mode}.json"
            archived_counts = study / (
                "measurement.json" if mode == "held" else "calibrate.json"
            )
            compare_exact_json(archived_counts, generated_counts)
            compare_exact_json(
                study / f"{mode}-provenance.json",
                scratch / f"{mode}-provenance.json",
            )
            payload_name = f"{mode}-issued.tsv.gz"
            report["gzip_payloads"][payload_name] = compare_gzip_payload(
                study / payload_name,
                scratch / payload_name,
            )

        for mode, reference_name in (
            ("calibrate", "calibration-reveal-audit.json"),
            ("held", "held-audit.json"),
        ):
            output = run(
                [
                    sys.executable,
                    "verify_apparatus.py",
                    mode,
                    ".",
                    "--config",
                    "reveal.json",
                ],
                scratch,
            )
            generated = scratch / reference_name
            generated.write_bytes(output)
            report["numeric_json"][reference_name] = compare_numeric_json(
                study / reference_name,
                generated,
                arguments.rtol,
                arguments.atol,
            )

        generated_ledger = scratch / "wall-ledger.json"
        generated_ledger.write_bytes(
            run([sys.executable, "wall_ledger.py"], scratch)
        )
        report["numeric_json"]["wall-ledger.json"] = compare_numeric_json(
            study / "wall-ledger.json",
            generated_ledger,
            arguments.rtol,
            arguments.atol,
        )

        shutil.copyfile(scratch / "held.json", scratch / "measurement.json")
        for script_name, output_name in (
            ("forecast.py", "forecast.json"),
            ("score.py", "score.json"),
        ):
            run([sys.executable, script_name], scratch)
            report["numeric_json"][output_name] = compare_numeric_json(
                study / output_name,
                scratch / output_name,
                arguments.rtol,
                arguments.atol,
            )

        run([sys.executable, "plot.py"], scratch)
        generated_figure = scratch / "figure.svg"
        figure_bytes = generated_figure.read_bytes()
        if len(figure_bytes) < 100 or b"<svg" not in figure_bytes[:1000]:
            raise AssertionError("plot did not produce a valid SVG")
        report["generated_figure_bytes"] = len(figure_bytes)

        if fixture is not None:
            verify_fixture(
                fixture,
                study,
                arguments.archive.resolve() if arguments.archive else None,
                report["gzip_payloads"],
                load_json(scratch / "score.json"),
                arguments.rtol,
                arguments.atol,
            )
            report["fixture"] = str(arguments.fixture)

    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
