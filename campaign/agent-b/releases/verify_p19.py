"""Agent B · verify a pushed revision of the proposal PROBE-0019 in a fresh partial clone.

Usage: python3 verify_p19.py <commit sha> <empty checkout dir> > replay.json

Fetches the single commit from GitHub with a blob filter and checks out Agent B's lane and the shared manifests.
Checks every lane checksum list from B221 to B226 (the proposal ledger is named in each; two B221 entries that were
already stale on main are reported and not required); that the ledger holds exactly
one row, PROBE-0019, an acquisition-ready proposal with no canonical experiment, whose archive hash is the archive's;
that the archive equals the tracked proposal directory; that B226.csv is unchanged in shape and carries no row for the
proposal; relative links in the proposal pages and the open-group page; and reruns the planning calculation from the
extracted archive, requiring planning.json byte for byte and every number in the README tables to follow from it.
The figure is rerun and compared byte for byte only when matplotlib 3.11.2 is present (the runtime in environment.txt);
otherwise that check is reported as not run.  Standard library otherwise.
"""
import csv, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

sha, checkout = sys.argv[1], pathlib.Path(sys.argv[2]).resolve()
checkout.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE="1")
PY, PD = sys.executable, "campaign/agent-b/proposals/PROBE-0019"


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if r.returncode:
        sys.exit("FAILED %s\n%s" % (" ".join(map(str, cmd)), r.stdout))
    return r.stdout


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


run(["git", "init", "-q", "."], checkout)
run(["git", "remote", "add", "origin", "https://github.com/prabhatg/no-time-physics.git"], checkout)
run(["git", "sparse-checkout", "set", "campaign/agent-b", "campaign/releases"], checkout)
run(["git", "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha], checkout)
run(["git", "checkout", "-q", "FETCH_HEAD"], checkout)
out = {"commit": run(["git", "rev-parse", "HEAD"], checkout).strip(), "checks": {}}
assert out["commit"] == sha
c = out["checks"]
canonical, lists = set(), {}
for n in range(221, 227):
    lines = [l.split(None, 1) for l in (checkout / ("campaign/agent-b/releases/B%d.sha256" % n)).read_text().splitlines() if l.strip()]
    lists[n] = [(h, name.strip()) for h, name in lines]
    canonical |= {"/".join(name.split("/")[:2]) for _, name in lists[n] if name.startswith("experiments/")}
if canonical:
    run(["git", "sparse-checkout", "add"] + sorted(canonical), checkout)


def listed(name):
    """Hash of a listed file: from the checkout, or straight from the commit for single files outside it (docs pages)."""
    f = checkout / name
    if f.exists():
        return digest(f)
    r = subprocess.run(["git", "cat-file", "blob", "HEAD:" + name], cwd=checkout, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    return hashlib.sha256(r.stdout).hexdigest() if r.returncode == 0 else None


# Two entries of the B221 list were already stale on main before this revision: the shared B221 manifest and the
# task-graph snapshot were both revised after B221 closed.  They are reported, not required, and not touched here.
KNOWN_STALE = {221: {"campaign/releases/B221.csv", "campaign/agent-b/beads/beads.jsonl"}}
c["lane_checksum_lists"] = {"B%d" % n: all(listed(name) == h for h, name in rows if name not in KNOWN_STALE.get(n, ())) for n, rows in lists.items()}
c["stale_before_this_revision_not_required"] = {"B%d" % n: sorted(name for h, name in lists[n] if name in v and listed(name) != h) for n, v in KNOWN_STALE.items()}
c["lane_checksum_files"] = sum(len(v) for v in lists.values())
c["ledger_named_in_every_list"] = all(any(name.endswith("releases/proposals.csv") for _, name in rows) for rows in lists.values())
c["proposal_files_in_B226_list"] = {name for _, name in lists[226]} >= {"campaign/agent-b/archives/PROBE-0019.zip", "campaign/agent-b/releases/verify_p19.py"}

ledger = list(csv.DictReader(open(checkout / "campaign/agent-b/releases/proposals.csv", newline="")))
row = ledger[0]
c["ledger_one_row"] = len(ledger) == 1 and row["lane_id"] == "PROBE-0019" and row["owner"] == "Agent B" and row["status"] == "acquisition-ready proposal"
c["ledger_no_canonical_experiment"] = row["canonical_experiment"] == ""
c["ledger_archive_hash"] = digest(checkout / row["package"]) == row["archive_sha256"]
manifest = list(csv.DictReader(open(checkout / "campaign/releases/B226.csv", newline="")))
c["manifest_has_no_row_for_the_proposal"] = all(r["lane_id"] != "PROBE-0019" for r in manifest)
c["manifest_ids_unique"] = len({r["canonical_id"] for r in manifest}) == len(manifest)

tracked = run(["git", "ls-files", PD], checkout).split()
with zipfile.ZipFile(checkout / row["package"]) as z:
    names = sorted(z.namelist())
    c["archive_equals_proposal_directory"] = (names == sorted("PROBE-0019/" + t[len(PD) + 1:] for t in tracked)
                                              and all(z.read("PROBE-0019/" + t[len(PD) + 1:]) == (checkout / t).read_bytes() for t in tracked))
    work = pathlib.Path(tempfile.mkdtemp())
    z.extractall(work)
w = work / "PROBE-0019"
run([PY, "-I", "plan.py", "settings.json", "replayed.json"], w)
c["planning_identical"] = (w / "replayed.json").read_bytes() == (w / "planning.json").read_bytes()
p, s = json.load(open(w / "planning.json")), json.load(open(w / "settings.json"))
readme = (w / "README.md").read_text()


def sci(x):
    m, e = ("%.1e" % x).split("e")
    return "%s × 10%s" % (m, str(int(e)).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")))


quoted = [sci(v["sigma_species_difference"]) for st in p["stations"].values() for v in st["cases"].values()]
quoted += [sci(st["g_dh_over_c2"]) for st in p["stations"].values()]
quoted += [sci(u) for st in p["stations"].values() for u in st["u_needed"].values()]
quoted += [sci(v) for v in p["reproducibility_gate_bottom_minus_bottom"].values()]
top = p["stations"]["mountain summit, 2650 m"]
quoted += [sci(top["half_response_contrast"]), sci(top["contrast_from_a_potential_coupled_difference_of_1e-6"]), sci(top["cases"]["4.3e-18"]["bound_99"])]
quoted += ["%.0f h" % v["common_up_time_h_per_visit"] for v in p["averaging"].values()] + ["%.1f days" % v["wall_clock_days_per_visit"] for v in p["averaging"].values()]
quoted += ["%.2f cm" % (100 * p["local_height_offset_change_for_1e-18_m"]), "%.0f cm" % (100 * p["smallest_lift_excluding_half_response_at_5_sigma_m"]["3.0e-18"])]
missing = [q for q in quoted if q not in readme]
c["readme_numbers_follow_from_planning"] = not missing
c["readme_numbers_checked"] = len(quoted)
c["readme_numbers_missing"] = missing
c["half_response_at_least_1000_sigma_everywhere"] = min(v["half_response_in_sigma"] for st in p["stations"].values() for v in st["cases"].values()) >= 1000
try:
    import matplotlib
    if matplotlib.__version__ == "3.11.2":
        run([PY, "figure.py", "settings.json", "planning.json", "replayed.svg"], w)
        c["figure_identical"] = (w / "replayed.svg").read_bytes() == (w / "figure.svg").read_bytes()
    else:
        c["figure_identical"] = None
except ImportError:
    c["figure_identical"] = None

tree = set(run(["git", "ls-tree", "-r", "--name-only", "HEAD"], checkout).split("\n"))
bad = []
for page in (PD + "/README.md", PD + "/sources.md", "campaign/agent-b/releases/B226-open-group.md"):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", (checkout / page).read_text()):
        if target.startswith("http"):
            continue
        t = os.path.normpath(os.path.join(os.path.dirname(page), target)).rstrip("/")
        if t not in tree and not any(x.startswith(t + "/") for x in tree):
            bad.append(page + " -> " + target)
c["broken_relative_links"] = bad
required = ["ledger_named_in_every_list", "proposal_files_in_B226_list", "ledger_one_row", "ledger_no_canonical_experiment", "ledger_archive_hash",
            "manifest_has_no_row_for_the_proposal", "manifest_ids_unique", "archive_equals_proposal_directory", "planning_identical",
            "readme_numbers_follow_from_planning", "half_response_at_least_1000_sigma_everywhere"]
ok = all(c[k] for k in required) and all(c["lane_checksum_lists"].values()) and not bad and c["figure_identical"] is not False
out["environment"] = {"python": sys.version.split()[0]}
out["result"] = "PASS" if ok else "FAIL"
print(json.dumps(out, indent=1, ensure_ascii=False))
sys.exit(0 if ok else 1)
