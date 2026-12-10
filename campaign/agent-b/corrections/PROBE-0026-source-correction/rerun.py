"""Agent B · PROBE-0026 source correction: rerun the frozen scorer on the corrected row.  Standard library only.

Usage (from the repository root): python3 campaign/agent-b/corrections/PROBE-0026-source-correction/rerun.py

Extracts the registered study ZIP (unchanged since the merge), runs its frozen score.py on
readings-source-corrected.json, and compares the result with score-source-corrected.json: byte for byte on
Python 3.12 or later, every verdict and list identical and numbers to 1e-9 on earlier interpreters.  Reruns the
study's post-score checks on the corrected row, and confirms that the registered score in the ZIP is still the
registered one and that exactly one reading differs.
"""
import json, pathlib, subprocess, sys, tempfile, zipfile

here = pathlib.Path(__file__).resolve().parent
root = here.parents[3]
work = pathlib.Path(tempfile.mkdtemp())
zipfile.ZipFile(root / "campaign/agent-b/archives/PROBE-0026.zip").extractall(work)
study = work / "PROBE-0026"


def close(a, b, tol=1e-9):
    if isinstance(a, dict):
        return isinstance(b, dict) and a.keys() == b.keys() and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, list):
        return isinstance(b, list) and len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, float) or isinstance(b, float):
        return abs(a - b) <= tol * max(1.0, abs(a), abs(b))
    return a == b


out = work / "corrected.json"
subprocess.run([sys.executable, "score.py", "inputs/register.json", str(here / "readings-source-corrected.json"), str(out)], cwd=study, check=True, stdout=subprocess.DEVNULL)
got, kept = json.load(open(out)), json.load(open(here / "score-source-corrected.json"))
extras = work / "extras.json"
subprocess.run([sys.executable, "extras.py", "../inputs/register.json", str(here / "readings-source-corrected.json"), str(out), str(extras)], cwd=study / "post-score", check=True, stdout=subprocess.DEVNULL)
registered = json.load(open(study / "score.json"))
rows_reg = {h["id"]: h for h in json.load(open(study / "inputs/readings.json"))["held_out"]}
rows_cor = {h["id"]: h for h in json.load(open(here / "readings-source-corrected.json"))["held_out"]}
only = sorted(i for i in rows_reg if rows_reg[i] != rows_cor[i])
report = {"corrected_score_reproduced": close(got, kept),
          "corrected_checks_after_the_score_reproduced": close(json.load(open(extras)), json.load(open(here / "extras-source-corrected.json"))),
          "identical_bytes": out.read_bytes() == (here / "score-source-corrected.json").read_bytes() if sys.version_info >= (3, 12) else "not expected before Python 3.12",
          "only_row_changed": only,
          "registered_verdict_in_the_archive": registered["verdict"],
          "corrected_verdict": got["verdict"],
          "z_spencer_jones": {"registered": registered["held_out"]["T-EROS-1931"]["z"], "corrected": got["held_out"]["T-EROS-1931"]["z"]},
          "rival_candidate_minus_rival": {"registered": [registered["rival_R1"]["joint_log_density"]["candidate_minus_rival"], registered["rival_R1"]["marginal_sum_log_density"]["candidate_minus_rival"]],
                                          "corrected": [got["rival_R1"]["joint_log_density"]["candidate_minus_rival"], got["rival_R1"]["marginal_sum_log_density"]["candidate_minus_rival"]]},
          "corrected_with_unlabelled_uncertainties_widened": got["sensitivity"]["unlabelled_uncertainties_widened_as_probable_errors"]["primary_beyond"]}
ok = report["corrected_score_reproduced"] and report["corrected_checks_after_the_score_reproduced"] and only == ["T-EROS-1931"] and registered["verdict"].startswith("FAIL-TRANSFER: 4 of 6") and got["verdict"].startswith("FAIL-TRANSFER: 3 of 6")
report["result"] = "PASS" if ok else "FAIL"
print(json.dumps(report, indent=1))
sys.exit(0 if ok else 1)
