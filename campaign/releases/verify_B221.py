"""Verify the five B221 studies on an exact public Git revision in two clean checkouts."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import posixpath
import re
import subprocess
import sys
import tempfile
import zipfile

PARTIAL="7bddf3fae750e7578535cac39ab0ccb28be48d85"
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("revision",help="exact 40-hex public commit")
p.add_argument("checkout",type=Path,help="new, nonexistent destination")
p.add_argument("--repo",default="https://github.com/prabhatg/no-time-physics.git",
               help="Git URL or local mirror for the complete revision")
p.add_argument("--peer-python",default=sys.executable,help="Python for B's original revision-scoped verifier")
p.add_argument("--peer-mode",choices=["bounded","exact"],default="bounded")
args=p.parse_args()
if not re.fullmatch("[0-9a-f]{40}",args.revision):p.error("Use the full commit SHA")
root=args.checkout.resolve()
root.mkdir(parents=True,exist_ok=False)
os.environ.update(OPENBLAS_NUM_THREADS="1",OMP_NUM_THREADS="1",PYTHONDONTWRITEBYTECODE="1",MPLBACKEND="Agg")
# A's original shell scripts invoke python3 by name.
os.environ["PATH"]=str(Path(sys.executable).parent)+os.pathsep+os.environ.get("PATH","")

def run(cmd,cwd,env=None):
    result=subprocess.run(cmd,cwd=cwd,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"{cmd}: {result.stdout[-2500:]}")
    return result.stdout.strip()

def git(*cmd): return run(["git",*cmd],root)
def hash_file(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read_rows(path):
    with path.open(newline="") as fd:return list(csv.DictReader(fd))

git("init","-q")
git("remote","add","origin",str(Path(args.repo).resolve()) if Path(args.repo).exists() else args.repo)
git("config","remote.origin.promisor","true")
git("config","remote.origin.partialclonefilter","blob:none")
git("fetch","--depth=1","--filter=blob:none","--no-tags","origin",args.revision)
git("sparse-checkout","init","--no-cone")
patterns=["/campaign/releases/","/campaign/agent-a/archives/LAW-001[789].zip",
          "/campaign/agent-a/studies/LAW-001[789]/","/campaign/agent-a/peer/B221-source-histories/",
          "/campaign/agent-b/archives/PROBE-000[12].zip","/campaign/agent-b/releases/",
          "/docs/B221*","/docs/theory-after-B221*","/docs/evidence*221*","/docs/evidence.md",
          "/experiments/T57[89]/","/experiments/T58[01]/","/experiments/G640/"]
git("sparse-checkout","set","--no-cone",*patterns)
git("checkout","--detach",args.revision)
assert git("rev-parse","HEAD")==args.revision
tree=set(git("ls-tree","-r","--name-only","HEAD").splitlines())
run(["sha256sum","-c","campaign/releases/B221-complete.sha256"],root)
manifest=root/"campaign/releases/B221.csv"
expected=[("PROBE-0001","T578"),("PROBE-0002","G640"),("LAW-0017","T579"),("LAW-0018","T580"),("LAW-0019","T581")]
rows=read_rows(manifest)
assert [(r["lane_id"],r["canonical_id"]) for r in rows]==expected
assert (root/"docs/evidence.md").read_bytes()==(root/"docs/evidence_B221-complete.md").read_bytes()
assert all(hash_file(root/r["archive"])==r["archive_sha256"] for r in rows)
links=["docs/evidence.md","docs/evidence_B221-complete.md","docs/B221-final.md",
       "docs/theory-after-B221-final.md","docs/B221-peer-provenance.md",
       "campaign/releases/B221-history.md","campaign/releases/B221-replay.md","campaign/releases/B221-download.md"]
for row in rows:
    for name in ("README.md","result.md"):links.append("experiments/"+row["canonical_id"]+"/"+name)
for file in links:
    for url in re.findall(r"\]\(([^ )]+)\)",(root/file).read_text()):
        if url.startswith(("https://","http://","mailto:","#")):continue
        path=posixpath.normpath(posixpath.join(posixpath.dirname(file),url.split("#",1)[0]))
        if path not in tree and not any(k.startswith(path.rstrip("/")+"/") for k in tree):
            raise ValueError(f"Broken link: {file} → {url}")

out={"revision":args.revision,"runtime_python":sys.version.split()[0],"checksums_verified":True,"links_valid":True,"studies":{}}
with tempfile.TemporaryDirectory(prefix="b221-five-") as work:
    tmp=Path(work)
    # B's original verifier and checksums covered the first two rows of the
    # common manifest and their then-current documents. Run that actual dated
    # verifier at its own revision, then match its archive bytes to this release.
    git("fetch","--depth=1","--filter=blob:none","--no-tags","origin",PARTIAL)
    old=tmp/"verify_public_at_partial.py"
    old.write_bytes(subprocess.check_output(["git","-C",root,"show",PARTIAL+":campaign/agent-b/releases/verify_public.py"]))
    env=dict(os.environ,TMPDIR=str(tmp))
    old_result=run([args.peer_python,old,PARTIAL,tmp/"peer-partial","--mode",args.peer_mode],root,env)
    receipt=json.loads(old_result)
    assert receipt["all_passed"] and receipt["revision"]==PARTIAL
    old_manifest=tmp/"peer-partial/campaign/releases/B221.csv"
    assert manifest.read_bytes().startswith(old_manifest.read_bytes())
    assert rows[:2]==read_rows(old_manifest)
    for row in rows[:2]:
        assert hash_file(tmp/"peer-partial"/row["archive"])==hash_file(root/row["archive"])
        out["studies"][row["lane_id"]]={"canonical":row["canonical_id"],"original_zip_sha256":row["archive_sha256"],
                                         "original_two_study_replay":receipt["checks"][row["lane_id"]]}
    history=root/"campaign/agent-a/peer/B221-source-histories"
    run(["sha256sum","-c","SHA256SUMS"],history)
    source_map=json.loads((history/"provenance.json").read_text())["studies"]
    stems=[stage["original_public_commit"] for study in source_map for stage in study["snapshots"]]
    git("fetch","--depth=1","--filter=blob:none","--no-tags","origin",*stems)
    for study in source_map:
        restore=tmp/(study["lane"]+"-scoped")
        run([sys.executable,history/"restore.py",study["lane"],restore],tmp)
        clone=restore/"study"
        for stage in study["snapshots"]:
            original=git("rev-parse",stage["original_public_commit"]+":"+study["original_path"])
            rebuilt=run(["git","rev-parse",stage["reconstructed_commit"]+"^{tree}"],clone)
            assert original==rebuilt==stage["original_subtree"]
        out["studies"][study["lane"]]["verified_scoped_snapshot_trees"]=len(study["snapshots"])
    out["peer_historical_revision"]=PARTIAL
    out["peer_historical_runtime"]=receipt["runtime"]
    for row in rows[2:]:
        lane=row["lane_id"]
        folder=tmp/lane
        archive=root/row["archive"]
        with zipfile.ZipFile(archive) as z:
            assert z.testzip() is None
            for name in z.namelist():
                q=Path(name)
                if q.is_absolute() or ".." in q.parts or q.parts[0]!=lane: raise ValueError("Invalid archive path")
            z.extractall(tmp)
        native=root/"campaign/agent-a/studies"/lane
        assert (folder/"SHA256SUMS").read_bytes()==(native/"SHA256SUMS").read_bytes()
        run(["sha256sum","-c","SHA256SUMS"],folder)
        run(["sha256sum","-c","SHA256SUMS"],native)
        gitdir=tmp/(lane+"-history")
        run(["git","clone","-q","-b","study",str(folder/"history.bundle"),gitdir],tmp)
        assert run(["git","rev-parse","HEAD"],gitdir)==row["scoped_score"]
        assert run(["git","rev-list","--max-parents=0","HEAD"],gitdir)==row["scoped_freeze"]
        for name in run(["git","ls-files"],gitdir).splitlines():
            assert (folder/name).read_bytes()==(gitdir/name).read_bytes(),name
        if lane=="LAW-0018":
            cmd=[sys.executable,"replay.py"]
        else:
            cmd=["sh","replay.sh"]
        # Compare regenerated evidence bytes with the packaged scores.
        score_name={"LAW-0017":"results.json","LAW-0018":"score.json","LAW-0019":"up-evaluation.json"}[lane]
        prior=(folder/score_name).read_bytes()
        log=run(cmd,folder)
        assert (folder/score_name).read_bytes()==prior
        out["studies"][lane]={"canonical":row["canonical_id"],"original_zip_sha256":row["archive_sha256"],
                              "scoped_freeze":row["scoped_freeze"],"scoped_score":row["scoped_score"],
                              "replay_command":" ".join(cmd),"score_bytes_match":True,"last_replay_line":log.splitlines()[-1] if log else ""}
out["all_five_passed"]=len(out["studies"])==5
print(json.dumps(out,indent=2))
