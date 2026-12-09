#!/usr/bin/env python3
"""Prepare five standalone experiment archives and their checkpoint in a new release overlay."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import io
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tarfile
from tempfile import TemporaryDirectory
import zipfile

import verify_archive

BASE = "261af55a5498067c1c6bbc1c6b0e2c6577daf4bf"
ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *map(str, args)])


def commit_file(repo, name, ref="HEAD"):
    return git(repo, "show", f"{ref}:{name}")


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, str):
        path.write_text(value, encoding="utf-8")
    else:
        path.write_bytes(value)


def ids(batch):
    start = (batch-118)//2 * 5
    t = 320 + start
    g = 383 + start
    if batch % 2:
        return [f"T{t+3}", f"T{t+4}", f"G{g+2}", f"G{g+3}", f"G{g+4}"]
    return [f"T{t}", f"T{t+1}", f"T{t+2}", f"G{g}", f"G{g+1}"]


def next_ids(batch):
    assigned = ids(batch)
    return tuple(max(int(v[1:]) for v in assigned if v[0] == prefix)+1 for prefix in ("T","G"))


def zipped(files, path):
    """Canonical filenames, permissions and timestamps keep ZIP identity stable on a retry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as dest:
        for filename, original in sorted(files.items()):
            entry = zipfile.ZipInfo(filename, (1980,1,1,0,0,0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.create_system = 3
            entry.external_attr = ((stat.S_IFREG | (0o755 if os.access(original,os.X_OK) else 0o644)) << 16)
            dest.writestr(entry, original.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=6)


def sha(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def files_in(root):
    return {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}


def package(identifier, lane, stage):
    source = (lane / identifier).resolve()
    require((source/".git").is_dir(), f"{identifier} has no scoped Git repository")
    require(not git(source, "status", "--porcelain").strip(), f"{identifier} has uncommitted work")
    # Export the actual commit. Do not copy untracked scratch files from the working directory.
    study = stage/"experiments"/identifier
    study.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(git(source,"archive","--format=tar","HEAD"))) as exported:
        for item in exported:
            require(item.isdir() or item.isfile(),f"unsupported entry {item.name}")
            verify_archive.safe_name(item.name.rstrip("/"))
        exported.extractall(study, filter="data")
    files = files_in(study)
    required = {"README.md","result.md","environment.txt","protocol.md","replay.sh","replay-targets.txt"}
    require(required <= files.keys(), f"{identifier} missing {required-files.keys()}")
    require(any(re.search(r"\.(svg|png|pdf)$",n,re.I) for n in files), f"{identifier} missing figure")
    require(not {"history.bundle","SHA256SUMS"} & files.keys(), f"{identifier} contains reserved wrappers")
    targets = {v.strip() for v in (study/"replay-targets.txt").read_text().splitlines()
               if v.strip() and not v.startswith("#")}
    history = git(source,"rev-list","--reverse","HEAD").decode().splitlines()
    require(len(history)>=2,f"{identifier} has no prior freeze")
    # Numerical forecasts may themselves be regenerated output. A text/structured prediction
    # or forecast artifact must nevertheless be present before the other scores first appear.
    def is_freeze(rev):
        names = set(git(source,"ls-tree","-r","--name-only",rev).decode().splitlines())
        forecasts = {n for n in names if re.search("predict|forecast",n,re.I)}
        return ("protocol.md" in names and forecasts and any(n.endswith(".py") for n in names)
                and len(targets-names)>0)
    require(any(is_freeze(rev) for rev in history[:-1]), f"{identifier} missing scoped prescore forecast")
    branch = git(source,"symbolic-ref","HEAD").decode().strip()
    git(source,"bundle","create",study/"history.bundle",branch,"HEAD")
    files = files_in(study)
    write(study/"SHA256SUMS","".join(f"{sha(v)}  {k}\n" for k,v in sorted(files.items())))
    archive = stage/"project"/f"{identifier}_experiment.zip"
    zipped(files_in(study),archive)
    report = verify_archive.replay(archive)
    if report["frozen_source_or_protocol_changed_at_head"]:
        # Record corrections explicitly in the report; the public log always lists file names.
        require(any("correction" in n.lower() or "amend" in n.lower() for n in files),
                f"{identifier}: freeze changed, needs a documented correction: {report}")
    return report


def meta_check(info, batch):
    for key in ("title","finding","interpretation","supplied","next"):
        require(isinstance(info.get(key),str) and info[key].strip(), f"B{batch} missing {key}")
    rows = info["studies"]
    require(len(rows)==5 and {r["id"] for r in rows}==set(ids(batch)),
            f"B{batch} needs {ids(batch)}; got {[r.get('id') for r in rows]}")
    for row in rows:
        for key in ("id","title","finding","level"):
            require(isinstance(row.get(key),str) and row[key].strip(),
                    f"B{batch}: missing or empty {key}")


def historical(repo, stage, filename):
    path = stage/filename
    return path.read_bytes() if path.is_file() else commit_file(repo,filename)


def as_text(data):
    return data.decode().rstrip()


def table_field(text):
    return text.replace("|","\\|").replace("\n"," ")


def split_intro(data):
    title, _, rest = data.partition("\n")
    require(bool(rest),"cannot insert section after title")
    return title, rest.strip()


def docs(repo, stage, batch, records, replay_log, synthesis=""):
    info = records[-1]
    label = f"B{batch}"
    nt, ng = next_ids(batch)
    rows = info["studies"]
    doc = stage/"docs"
    write(doc/"research"/f"{label}.json",json.dumps(info,ensure_ascii=False,indent=2)+"\n")
    archives = [(f"project/{r['id']}_experiment.zip",s["archive_sha256"]) for r,s in zip(rows,replay_log)]
    write(doc/f"{label}_checksums.sha256","".join(f"{v}  {k}\n" for k,v in archives))
    write(doc/"replay"/f"{label}.jsonl","".join(json.dumps(r,sort_keys=True)+"\n" for r in replay_log))
    supplements = ""
    if info.get("references"):
        supplements = "\n## Measurement and method sources\n\n"+"\n\n".join(info["references"])+"\n"
    detail = ["| Experiment | Finding | Evidence level | Download |","|---|---|---|---|"]
    for r in rows:
        name = r["id"]
        detail.append(f"| [{name} · {table_field(r['title'])}](../experiments/{name}/result.md) | "
                      f"{table_field(r['finding'])} | {table_field(r['level'])} | "
                      f"[ZIP](../project/{name}_experiment.zip) |")
    title = info["title"]
    nextq = info["next"]
    report = f"# {label} · {title}\n\n{info['finding']}\n\n" + "\n".join(detail)
    report += (f"\n\n## Interpretation\n\n{info['interpretation']}\n\n## Supplied laws and scales\n\n"
               f"{info['supplied']}\n{supplements}\n## Next comparison\n\n{nextq}\n\n"
               f"[Theory checkpoint](theory-after-{label}.md) · [Archive SHA-256]({label}_checksums.sha256) · "
               f"[Independent clean replay log](replay/{label}.jsonl) · [Verifier](replay/verify_archive.py)\n")
    write(doc/f"{label}.md",report)
    write(doc/f"theory-after-{label}.md",
          f"# Theory after {label}\n\n"+(synthesis.strip()+"\n\n" if synthesis else "")
          +f"{info['interpretation']}\n\n## Evidence in {label}\n\n{info['finding']}\n\n"
          +"\n\n".join(f"**{r['id']} · {r['title']}.** {r['finding']} {r['level']} "
                       f"[Result](../experiments/{r['id']}/result.md) · "
                       f"[Registered protocol](../experiments/{r['id']}/protocol.md)" for r in rows)
          +f"\n\n## Supplied structure and limits\n\n{info['supplied']}\n{supplements}\n"
           f"## Next falsifiable comparison\n\n{nextq}\n\nNext available identifiers are T{nt} and G{ng}.\n\n"
           f"[Previous theory checkpoint](theory-after-B{batch-1}.md) · [Batch and downloads]({label}.md) · "
           f"[Evidence snapshot](evidence_{label}.md)\n")
    ongoing = [(118+i, record) for i,record in enumerate(records)]
    index = (f"# Physics without fundamental time\n\n**Current checkpoint {label} · T{nt-1} and G{ng-1}.** "
             f"{info['finding']}\n\n[Theory after {label}](theory-after-{label}.md) · "
             "[Physics areas and assumptions](physics-areas.md) · [B-series history](B-series-status.md)\n\n"
             "## Experiments and original archives\n\n")
    for n, record in reversed(ongoing):
        index += (f"- [B{n} · {record['title']}](B{n}.md) · [Archive SHA-256](B{n}_checksums.sha256) · "
                  f"[Clean replays](replay/B{n}.jsonl)\n")
    index += (f"\n[Earlier evidence through B117](evidence_B117.md) · [B108 signed-tilt prediction]"
              f"(theory/B108-clock-transfer/symmetry.md)\n\n## Next comparison\n\n{nextq}\n\n"
              f"The next available identifiers are T{nt} and G{ng}.\n")
    final_link = ""
    if batch == 137:
        final_link = "[100-experiment download](../project/B118-B137.zip) · [SHA-256](B118-B137_download.sha256)"
        paragraphs = [para.strip() for para in synthesis.strip().split("\n\n") if para.strip() and
                      not para.lstrip().startswith(("#","|","- ","1.","```"))]
        summary = paragraphs[0] if paragraphs else info["interpretation"]
        old_intro = index[:index.index("## Experiments and original archives")]
        index = index.replace(old_intro,
            "# Physics without fundamental time\n\n**B118–B137 · 100 experiments, T320–T369 and G383–G432.** "
            +summary+"\n\n[Cumulative theory through B137](theory-after-B137.md) · "+final_link
            +" · [Physics areas and supplied assumptions](physics-areas.md)\n\n",1)
        index += ("\n## Correction to the B120 clock reading\n\n"
                  "T326’s original evaluator omitted later impulses and assigned lever arms by encounter order. "
                  "The published score is retained. The [B121 correction](B121.md#interpretation) identifies the "
                  "affected phase and recoil channels. The [B125 regression and new feedback cases](B125.md) "
                  "test the bond-indexed readout. [Original T326 scores](../experiments/T326/scores.csv)\n")
    for filename in ("evidence.md",f"evidence_{label}.md"):
        write(doc/filename,index)
    for filename,additional in (
        ("README.md",f"**{label} · T{nt-1} and G{ng-1}.** {info['finding']} "
         f"[Evidence and downloads](docs/evidence.md) · [Theory checkpoint](docs/theory-after-{label}.md)"),
        ("docs/B-series-status.md", f"B118–{label} add {(batch-117)*5} studies. The B-series now covers {batch*5} "
         f"studies in {batch} batches. Next available identifiers are T{nt} and G{ng}. "
         f"[Current evidence](evidence.md) · [Theory checkpoint](theory-after-{label}.md)"),
        ("docs/physics-areas.md","\n\n".join(
            f"## B{n} · {record['title']}\n\n{record['finding']}\n\n{record['supplied']} "
            f"[Results and evidence levels](B{n}.md)" for n,record in reversed(ongoing)))):
        original = as_text(commit_file(repo,filename,BASE))
        heading,rest = split_intro(original)
        if filename=="README.md":
            rest=rest.replace("**B117 · T319 and G382.**", "**Historical checkpoint B117 · T319 and G382.**", 1)
            rest=rest.replace("[Current theory](docs/theory-after-B117.md)",
                              "[Theory at B117](docs/theory-after-B117.md)",1)
        if not filename.endswith("physics-areas.md"):
            group = [f"[B{n}](B{n}.md)" for n,_ in ongoing]
            if "status" in filename:
                additional += "\n\n"+" · ".join(group)
            elif final_link:
                plain_summary = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", summary)
                additional= (f"**B118–B137 · 100 experiments.** {plain_summary} "
                             "[Cumulative theory](docs/theory-after-B137.md) · [Evidence and reports](docs/evidence.md)")
                additional += " · "+final_link.replace("../project/","project/").replace("(B118-B137_download","(docs/B118-B137_download")
        write(stage/filename,heading+"\n\n"+additional+"\n\n"+rest+"\n")


def aggregate(repo,stage, include_zip=True):
    """Build the final portable download with original ZIPs and their dependency-free verifier."""
    manifest = b"".join(historical(repo,stage,f"docs/B{n}_checksums.sha256") for n in range(118,138))
    totals = manifest.decode().splitlines()
    require(len(totals) == 100 and len({line.split()[1] for line in totals}) == 100,
            "100 unique original ZIPs required in final manifest")
    write(stage/"docs/B118-B137_originals.sha256", manifest)
    if not include_zip:
        return
    with TemporaryDirectory(prefix="physics-index-") as temp:
        root = Path(temp)
        names = ["docs/replay/verify_archive.py","docs/replay/collect_archives.py","docs/evidence_B117.md","docs/theory-after-B117.md"]
        for n in range(118,138):
            names.extend([f"docs/B{n}.md", f"docs/B{n}_checksums.sha256", f"docs/replay/B{n}.jsonl",
                          f"docs/theory-after-B{n}.md",f"docs/evidence_B{n}.md",f"docs/research/B{n}.json"])
            names.extend(f"project/{identifier}_experiment.zip" for identifier in ids(n))
        names.extend(["docs/evidence.md","docs/B-series-status.md","docs/physics-areas.md","docs/B118-B137_originals.sha256"])
        names.extend("docs/theory/B137-formal/"+p for p in files_in(stage/"docs/theory/B137-formal"))
        for name in names:
            write(root/name,historical(repo,stage,name))
        write(root/"README.md",
              "# B118–B137 experiment download\n\nThe 100 original study ZIPs include frozen scoped Git histories, "
              "numerical data, sources, and regeneration scripts. The reports also link to the browsable study "
              "directories in the public repository. Extract an individual ZIP to inspect those files offline. "
              "The outer ZIP hash is published separately.\n\n"
              "Run from this directory in Bash using the interpreters and packages named in each environment.txt.\n\n"
              "```bash\nset -e\nfor n in {118..137}; do\n  sha256sum -c docs/B${n}_checksums.sha256\n"
              "  mapfile -t archives < <(awk '{print $2}' docs/B${n}_checksums.sha256)\n"
              "  python3 docs/replay/verify_archive.py \"${archives[@]}\" > /tmp/B${n}.jsonl\n"
              "  diff docs/replay/B${n}.jsonl /tmp/B${n}.jsonl\ndone\n```\n")
        target = stage/"project/B118-B137.zip"
        zipped(files_in(root),target)
        write(stage/"docs/B118-B137_download.sha256",f"{sha(target)}  project/B118-B137.zip\n")


def prepare(repo,lane,batch,out, catalog_only=False):
    require(not out.exists(),f"choose a new overlay directory: {out}")
    require(118<=batch<=137,"unsupported batch")
    # Publication order: a release overlay may only be prepared against its predecessor.
    names = set(git(repo,"ls-tree","-r","--name-only","HEAD","docs").decode().splitlines())
    require(f"docs/evidence_B{batch-1}.md" in names and f"docs/evidence_B{batch}.md" not in names,
            "repository HEAD must be the preceding completed batch")
    info = json.loads((lane/f"B{batch}.json").read_text())
    meta_check(info,batch)
    records = [json.loads(commit_file(repo,f"docs/research/B{n}.json")) for n in range(118,batch)] + [info]
    out.parent.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=out.parent,prefix=f".stage-B{batch}-") as temp:
        stage = Path(temp)/"data"
        stage.mkdir()
        with ThreadPoolExecutor(max_workers=3) as pool:
            logs = list(pool.map(lambda row: package(row["id"],lane,stage),info["studies"]))
        synthesis = ""
        if batch == 137:
            final = lane/"B137.synthesis.md"
            synthesis = final.read_text() if final.exists() else (
                "## Results since B117\n\n"+"\n\n".join(
                    f"**B{n} · {r['title']}.** {r['finding']} {r['interpretation']} [Evidence](B{n}.md)"
                    for n, r in enumerate(records,118)))
        docs(repo,stage,batch,records,logs,synthesis)
        if batch==137:
            shutil.copyfile(ROOT/"collect_archives.py",stage/"docs/replay/collect_archives.py")
            final_guide=stage/"docs/B137.md"
            write(final_guide,final_guide.read_text()+"\n## Collect the portable archive set from Git\n\n"
                  "From a checkout at this release run `python3 docs/replay/collect_archives.py originals.zip`. "
                  "The script reads all 100 ZIPs from the selected commit and verifies their published SHA-256 "
                  "before writing a local archive of the originals. [Download collector](replay/collect_archives.py) · "
                  "[Manifest](B118-B137_originals.sha256)\n")
            formal_dir = ROOT/"formal"
            if (formal_dir/"README.md").is_file():
                shutil.copytree(formal_dir,stage/"docs/theory/B137-formal",
                                ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
                # The final public theory and both evidence indexes point to the supplementary calculations.
                for page in ("theory-after-B137.md","evidence.md","evidence_B137.md"):
                    dest=stage/"docs"/page
                    write(dest,dest.read_text()+"\n[Formal checks of clock reflection, record ambiguity and signed loop action](theory/B137-formal/README.md)\n")
            for target,baseline in (("README.md","docs/"),("docs/evidence.md",""),
                                    ("docs/evidence_B137.md","")):
                page=stage/target
                content=page.read_text()
                if catalog_only:
                    original = ("[100-experiment download](project/B118-B137.zip) · [SHA-256](docs/B118-B137_download.sha256)"
                                if target=="README.md" else
                                "[100-experiment download](../project/B118-B137.zip) · [SHA-256](B118-B137_download.sha256)")
                    content=content.replace(original, f"[All 100 original ZIP hashes]({baseline}B118-B137_originals.sha256)")
                else:
                    content += f"\n[SHA-256 of all 100 original archives]({baseline}B118-B137_originals.sha256)\n"
                collector = baseline+"replay/collect_archives.py"
                content += f"\n[Collect and verify all originals from a Git checkout]({collector})\n"
                write(page,content)
            aggregate(repo,stage,include_zip=not catalog_only)
        stage.rename(out)
    print(f"B{batch}: verified five scoped histories, ZIP manifests and clean replays. Prepared {out}",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch",type=int)
    parser.add_argument("lane",type=Path)
    parser.add_argument("repo",type=Path)
    parser.add_argument("out",type=Path)
    parser.add_argument("--catalog-only",action="store_true",help="publish 100-archive manifest and individual links without an aggregate")
    args=parser.parse_args()
    prepare(args.repo.resolve(),args.lane.resolve(),args.batch,args.out.resolve(),args.catalog_only)
