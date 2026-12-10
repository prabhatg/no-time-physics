"""Build an independent, portable LAW-0027 freeze or a verified release on local disk."""
import argparse
import hashlib
import json
import importlib.metadata
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

from replay import replay


HERE = Path(__file__).resolve().parent
LANE = "LAW-0027"
# Public scoped objects use stable identities and normalized dates. Their
# evidentiary chronology comes from the actual public freeze and result commits.
IDENTITY = {"GIT_AUTHOR_NAME":"Agent A", "GIT_COMMITTER_NAME":"Agent A",
            "GIT_AUTHOR_EMAIL":"agent-a@example.invalid", "GIT_COMMITTER_EMAIL":"agent-a@example.invalid",
            "GIT_AUTHOR_DATE":"2000-01-01T00:00:00+0000", "GIT_COMMITTER_DATE":"2000-01-01T00:00:00+0000",
            "GIT_CONFIG_NOSYSTEM":"1", "GIT_CONFIG_GLOBAL":os.devnull}
PRIVATE = {".git", "__pycache__", ".pytest_cache", ".venv"}
ALLOWED = {".md", ".txt", ".json", ".py", ".csv", ".tsv", ".toml", ".sh", ".svg", ".sha256", ".log"}


def dump(path, obj):
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False)+"\n")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(root, *args):
    p = subprocess.run(["git", "-c", "core.hooksPath="+os.devnull, "-c", "commit.gpgSign=false",
                        "-C", str(root), *map(str,args)], check=True, stdout=subprocess.PIPE,
                       stderr=subprocess.PIPE, env=dict(os.environ, **IDENTITY))
    return p.stdout.decode().strip()


def checked_new(path):
    if path.exists():
        raise FileExistsError(f"Use a new output directory: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)


def public_files(source):
    for p in sorted(source.rglob("*")):
        rel = p.relative_to(source)
        if set(rel.parts) & PRIVATE:
            continue
        if p.is_symlink() or any(x.startswith(".") for x in rel.parts):
            raise ValueError(f"Refusing hidden or linked input: {rel}")
        if p.is_dir():
            continue
        if p.suffix.lower() not in ALLOWED:
            raise ValueError(f"Unexpected input type (external documents stay outside): {rel}")
        yield rel


def add_public(source, target):
    for rel in public_files(source):
        dest = target/rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            if dest.read_bytes() != (source/rel).read_bytes():
                raise ValueError(f"Score overlay changes the frozen file: {rel}")
            continue
        shutil.copyfile(source/rel, dest)
        dest.chmod(0o644)


def commit(repo, message):
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", message)
    return git(repo, "rev-parse", "HEAD")


def freeze(args):
    out = args.checkpoint.resolve()
    checked_new(out)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        temp = Path(tmp)
        repo, ck = temp/"history", temp/"checkpoint"
        repo.mkdir()
        ck.mkdir()
        git(repo, "init", "-q", "-b", "main", "--object-format=sha1")
        add_public(args.freeze.resolve(), repo)
        scoped = commit(repo, "Agent A: freeze LAW-0027 before reading the target")
        git(repo, "bundle", "create", ck/"forecast.bundle", "main", "HEAD")
        git(repo, "bundle", "verify", ck/"forecast.bundle")
        dump(ck/"freeze-manifest.json", {"lane_id":LANE, "scoped_freeze":scoped,
             "sha256":{str(rel):digest(repo/rel) for rel in public_files(repo)},
             "forecast_bundle_sha256":digest(ck/"forecast.bundle"),
             "chronology":"Scoped commit dates normalized. The public Git freeze establishes ordering."})
        ck.rename(out)
    print(scoped)


def adopt(args):
    out = args.checkpoint.resolve()
    checked_new(out)
    source = args.scoped_repo.resolve()
    revision = git(source, "rev-parse", args.revision+"^{commit}")
    branch = git(source, "rev-parse", "--abbrev-ref", "HEAD")
    if (git(source,"rev-parse","HEAD") != revision or
            git(source,"rev-list","--count",revision) != "1"):
        raise ValueError("Expected the original standalone root freeze checked out at HEAD")
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        temp = Path(tmp)
        repo, ck = temp/"source", temp/"checkpoint"
        ck.mkdir()
        git(temp, "clone", "--no-local", "--single-branch", "--branch", branch, "-q", source, repo)
        git(repo, "branch", "-M", "main")
        names = [p.as_posix() for p in public_files(repo)]
        if sorted(git(repo, "ls-files").splitlines()) != sorted(names):
            raise ValueError("Source tree includes files outside the public scientific inventory")
        git(repo, "bundle", "create", ck/"forecast.bundle", "main", "HEAD")
        git(temp, "clone", "-q", ck/"forecast.bundle", temp/"restored")
        if git(temp/"restored","rev-parse","HEAD") != revision:
            raise ValueError("Could not restore original freeze")
        dump(ck/"freeze-manifest.json", {"lane_id":LANE,"scoped_freeze":revision,
             "sha256":{name:digest(repo/name) for name in names},
             "forecast_bundle_sha256":digest(ck/"forecast.bundle"),
             "chronology":"Original pre-extraction scoped Git commit, preserved verbatim."})
        ck.rename(out)
    print(revision)


def files_in(root):
    return [p for p in sorted(root.rglob("*")) if p.is_file()]


def stable_zip(archive, folder):
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for p in files_in(folder):
            info = zipfile.ZipInfo(p.relative_to(folder).as_posix(), (2000,1,1,0,0,0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            out.writestr(info, p.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def release(args):
    out, ck = args.out.resolve(), args.checkpoint.resolve()
    checked_new(out)
    if not re.fullmatch(r"[0-9a-f]{40}", args.public_freeze):
        raise ValueError("Public freeze must be a full commit SHA")
    if not re.fullmatch(r"https://github\.com/prabhatg/no-time-physics/issues/[1-9][0-9]*", args.issue):
        raise ValueError("Expected a family issue in this project")
    initial = json.loads((ck/"freeze-manifest.json").read_bytes())
    if digest(ck/"forecast.bundle") != initial["forecast_bundle_sha256"]:
        raise ValueError("Freeze bundle checksum mismatch")
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp:
        temp = Path(tmp)
        repo, deliver = temp/"scope", temp/"deliver"
        study = deliver/"campaign"/"agent-a"/"studies"/LANE
        archives = deliver/"campaign"/"agent-a"/"archives"
        study.mkdir(parents=True)
        archives.mkdir(parents=True)
        archive = archives/(LANE+".zip")
        git(temp, "clone", "-q", ck/"forecast.bundle", repo)
        if git(repo, "rev-parse", "HEAD") != initial["scoped_freeze"]:
            raise ValueError("Frozen commit mismatch")
        for name, hash_value in initial["sha256"].items():
            if digest(repo/name) != hash_value:
                raise ValueError(f"Source mismatch in scoped snapshot: {name}")
        add_public(args.score_overlay.resolve(), repo)
        if not (repo/"replay.py").exists():
            shutil.copyfile(HERE/"replay.py", repo/"replay.py")
        if not (repo/"plot_contrast.py").exists():
            shutil.copyfile(HERE/"plot_contrast.py", repo/"plot_contrast.py")
        for utility in ("package.py","make_replay_plan.py"):
            if not (repo/utility).exists():
                shutil.copyfile(HERE/utility, repo/utility)
        dump(repo/"release-environment.json", {"python":sys.version.split()[0],
             "matplotlib":importlib.metadata.version("matplotlib"),"numpy":importlib.metadata.version("numpy"),
             "git":subprocess.check_output(["git","--version"],text=True).strip(),
             "plot_backend":"Agg, SVG with reproducible IDs","network_for_replay":False})
        (repo/"RECOVERY.md").write_text(
            "# Recovering LAW-0027\n\n"
            "Extract the original ZIP into a new directory. Its SHA-256 is recorded in the release manifest. "
            "From that directory, run the following commands. The package records Python, numerical and rendering "
            "versions in release-environment.json. The score can be reproduced from the public extraction records "
            "without downloading the primary publication.\n\n"
            "```sh\nsha256sum -c SHA256SUMS\npython3 -m unittest -v test_ordinate_score\n"
            "python3 replay.py\ngit clone history.bundle recovered\n"
            "git clone forecast.bundle recovered-freeze\n```\n\n"
            "The first clone restores both the scoped forecast and score commits. The second restores only "
            "the pre-extraction state. The public freeze is "
            f"[`{args.public_freeze[:12]}`](https://github.com/prabhatg/no-time-physics/commit/{args.public_freeze}). "
            f"The original scoped forecast is `{initial['scoped_freeze']}`. "
            "Replays regenerate the signed high-minus-low comparison, its frozen predictive envelopes and the "
            "original study figure. The independent raw reader extractions may be audited against the primary source "
            "identified in the protocol. The source PDF is distributed by its publisher.\n")
        subprocess.run([sys.executable, "plot_contrast.py", args.score_json, "figure.svg"], cwd=repo, check=True)
        if not any((repo/name).is_file() for name in ("protocol.md","calibration-and-extraction.md")):
            raise ValueError("Missing frozen protocol")
        for name in ("result.md","replay-plan.json",args.score_json,"figure.svg"):
            if not (repo/name).is_file():
                raise ValueError(f"Missing scientific release input {name}")
        plan = json.loads((repo/"replay-plan.json").read_bytes())
        products = {f for step in plan["steps"] for f in step["outputs"]}
        if not {args.forecast_json,args.score_json,"figure.svg"} <= products:
            raise ValueError("Replay must check the frozen predictor output, score, and figure")
        first_replay = replay(repo)
        dump(repo/"replay.log", first_replay)
        scoped_score = commit(repo, "Agent A: archive LAW-0027 extraction, evaluation and replay")
        add_public(repo, study)
        shutil.copyfile(ck/"forecast.bundle", study/"forecast.bundle")
        shutil.copyfile(ck/"freeze-manifest.json", study/"freeze-manifest.json")
        git(repo, "bundle", "create", study/"history.bundle", "main", "HEAD")
        git(repo, "bundle", "verify", study/"history.bundle")
        sums = [(p.relative_to(study).as_posix(), digest(p)) for p in files_in(study)]
        (study/"SHA256SUMS").write_text("".join(f"{h}  {f}\n" for f,h in sums))
        stable_zip(archive, study)
        recovery = temp/"recovery"
        with zipfile.ZipFile(archive) as z:
            if z.testzip() is not None:
                raise ValueError("Archive CRC error")
            z.extractall(recovery)
        for name, expected in sums:
            if digest(recovery/name) != expected:
                raise ValueError(f"Archive recovery mismatch: {name}")
        if replay(recovery) != first_replay:
            raise ValueError("Replayed recovery does not match")
        git(temp, "clone", "-q", recovery/"history.bundle", temp/"recovered-history")
        if git(temp/"recovered-history", "rev-parse", "HEAD") != scoped_score:
            raise ValueError("Restored history mismatch")
        rel_study = study.relative_to(deliver).as_posix()
        output = {"owner":"Agent A","lane_id":LANE,"kind":"retrospective measurement comparison",
                  "issue":args.issue,"public_forecast":args.public_freeze,"scoped_freeze":initial["scoped_freeze"],
                  "scoped_score":scoped_score,"archive":archive.relative_to(deliver).as_posix(),
                  "archive_sha256":digest(archive),"clean_replay":rel_study+"/replay.log",
                  "peer_review":"Independent Agent B replay pending",
                  "input_files":len(sums),"source_archive_includes_primary_pdf":False}
        dump(deliver/"checkpoint-manifest.json", output)
        deliver.rename(out)
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="stage", required=True)
    fr = subs.add_parser("freeze")
    fr.add_argument("--freeze", type=Path, required=True)
    fr.add_argument("--checkpoint", type=Path, required=True)
    ad = subs.add_parser("adopt")
    ad.add_argument("--scoped-repo", type=Path, required=True)
    ad.add_argument("--revision", required=True)
    ad.add_argument("--checkpoint", type=Path, required=True)
    reparser = subs.add_parser("release")
    reparser.add_argument("--checkpoint", type=Path, required=True)
    reparser.add_argument("--score-overlay", type=Path, required=True)
    reparser.add_argument("--public-freeze", required=True)
    reparser.add_argument("--issue", required=True)
    reparser.add_argument("--out", type=Path, required=True)
    reparser.add_argument("--score-json", default="score.json")
    reparser.add_argument("--forecast-json", default="design-forecast.json")
    args = parser.parse_args()
    {"freeze":freeze,"adopt":adopt,"release":release}[args.stage](args)
