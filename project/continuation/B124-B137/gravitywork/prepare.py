"""Prepare and run one gravity batch only after parent released that batch."""
import argparse, json, os, platform, shutil, subprocess, sys
from pathlib import Path
from importlib import import_module
from adapt import selection

ROOT=Path(__file__).resolve().parent
MODELS={122:("weak","weak_specs"),127:("compact","compact_specs"),132:("cosmos","cosmos_specs"),137:("sky","sky_specs")}

def command(path,*args):
    subprocess.run(args,cwd=path,check=True,stdout=subprocess.PIPE)
def save(path,name,obj):
    (path/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n")

def main():
    parser=argparse.ArgumentParser();parser.add_argument("batch",type=int);parser.add_argument("selection");parser.add_argument("--score",action="store_true");p=parser.parse_args()
    model,mod=MODELS[p.batch];s=import_module(mod)
    out=ROOT;combined=[]
    adaptive,extra=selection(p.batch,ROOT.parent/"repo")
    p.selection+="\n\n"+adaptive
    for i,(ident,title,unit,question,rival,meaning) in enumerate(s.SPECS):
        path=out/ident
        tol=getattr(s,"THRESHOLDS",[2e-7]*5)[i]
        level=getattr(s,"LEVEL","Held-out synthetic probe from a shared mechanical calibration under supplied transducers and gravity.")
        accounting=getattr(s,"ACCOUNTING","All seven distinct issued preparations have readings. Each receives equal diagnostic weight. The synthetic source has deterministic capture, no recorder or detection loss, and no microscopic count time.")
        if not (path/".git").exists():
            path.mkdir(exist_ok=True)
            shutil.copy(ROOT/(model+".py"),path/"model.py");shutil.copy(ROOT/"study_runner.py",path/"run.py")
            cfg=dict(id=ident,title=title,axis=i,unit=unit,threshold=tol,
                     interpretation=meaning,supplied=s.SUPPLIED,accounting=accounting)
            if extra:
                with (path/"model.py").open("a") as stream:
                    stream.write("\n# Added after checking the preceding published result.\nCASES.extend("+repr(extra)+")\n")
                accounting=accounting.replace("seven distinct", "predeclared")
                cfg["accounting"]=accounting
            if hasattr(s,"study_notes"): cfg["measurement_note"]=s.study_notes(i)
            if p.batch==137 and i==1:cfg["measurement_note"]+=" "+adaptive
            save(path,"study.json",cfg)
            (path/"README.md").write_text(f'# {ident} · {title}\n\n{question}\n\nRun `bash replay.sh` with Python 3.12. See [protocol](protocol.md), [forecast](forecast.md), [results](result.md), [data](scores.csv) and [figure](figure.svg).\n')
            (path/"environment.txt").write_text(f"Python {platform.python_version()}, standard library only\nIEEE binary64\nLC_ALL=C / PYTHONDONTWRITEBYTECODE=1\n")
            (path/"replay.sh").write_text("#!/bin/sh\nset -eu\nexport LC_ALL=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0\nexec python3 -B run.py\n")
            (path/"replay.sh").chmod(0o755)
            (path/"replay-targets.txt").write_text("paths.csv\nscores.csv\nfigure.svg\nresult.md\nsummary.json\n")
            if ident=="T343":
                for file in ("check_pair.py","pair.smt2"):
                    shutil.copy(ROOT/file,path/file)
                with (path/"environment.txt").open("a") as stream:
                    stream.write("Formal algebra check uses system libz3 4.13.3.0 through Python ctypes.\n")
                (path/"replay.sh").write_text("#!/bin/sh\nset -eu\nexport LC_ALL=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0\npython3 -B check_pair.py\nexec python3 -B run.py\n")
                with (path/"replay-targets.txt").open("a") as stream:stream.write("pair-proof.json\n")
            notes=s.study_notes(i) if hasattr(s,"study_notes") else ""
            (path/"protocol.md").write_text(f"# {ident} · Frozen experiment\n\n{question}\n\n{p.selection}\n\n{s.BASE}\n\n{rival}\n\n{meaning}\n\n{s.SUPPLIED}\n\n{notes}\n\nThreshold for each primary reading: absolute residual ≤ {tol:g} {unit}. Record both models against the benchmark and preserve either failure. {accounting}\n")
            (path/"forecast.md").write_text(f"# {ident} · Frozen forecast\n\n{meaning}\n\n{rival}\n\nThe immutable case schedule and executable candidate and competitor forecasts appear in model.py, selected by study.json. Differences are signed as prediction minus evaluator. Use {tol:g} {unit} as the primary absolute tolerance. All branches remain visible regardless of score.\n")
            command(path,"git","init","-q","-b","main");command(path,"git","config","user.name","Time in physics");command(path,"git","config","user.email","research@users.noreply.github.com")
            shutil.copy(ROOT/"forecast.py",path/"forecast.py")
            command(path,sys.executable,"-B","forecast.py")
            command(path,"git","add",".");command(path,"git","commit","-qm","Freeze protocol, held-outs, numerical predictions, evaluator and thresholds")
        if p.score:
            if not (path/"summary.json").exists():
                command(path,"bash","replay.sh");command(path,"git","add",".");command(path,"git","commit","-qm","Record all primary outcomes and refinement")
            result=json.loads((path/"summary.json").read_text())
            combined.append(dict(id=ident,title=title,finding=result["finding"],level=level))
    if p.score:
        extra=s.batch_summary(combined) if hasattr(s,"batch_summary") else combined[0]["finding"]
        save(out,f"B{p.batch}.json",dict(title=s.TITLE,finding=extra,interpretation=p.selection+" "+s.INTERPRETATION,
                                         supplied=s.SUPPLIED,next=s.NEXT,studies=combined))
if __name__=="__main__": main()
