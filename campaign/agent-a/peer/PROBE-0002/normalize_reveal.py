"""Post-reveal adapter. Verify the frozen endpoints and the count owner’s committed source."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path
import tarfile

root=Path(__file__).resolve().parent
reveal=root/"revealed/upstream/reveal"
def check(path,digest):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest, str(path)
def noduplicates(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise ValueError("Duplicate JSON field "+str(k))
        d[k]=v
    return d
check(root/"agent-a-spatial-forecast.json","9c831336ebc7f15f6ce7b20e8be5a29ec16f1c6e1f14291474f877525f53b724")
check(root/"score_after_release.py","493a0e0b980c71344903c7870dac3c37a54662674ad4d3345bf147a32a6008b3")
check(reveal/"sealed-truth-and-stage.json","c08e92ff74527fd8bf86acf52bd31f8a03a2455ced0fd26f207bcc8c88cec29e")
check(reveal/"sealed-source.tar.gz","87003430306b93a5f55f7d3bd87475b0e5c225e9946c778a19dd9dad31ae11eb")
with tarfile.open(reveal/"sealed-source.tar.gz","r:gz") as t:
    entries=set()
    for info in t.getmembers():
        if info.name not in {"make_specimens.py","coverage_study.py","SALT-source.txt"} or not info.isfile() or info.name in entries: raise ValueError(info.name)
        entries.add(info.name)
        assert t.extractfile(info).read()==(reveal/"sealed-source"/info.name).read_bytes()
    assert len(entries)==3
frozen=json.loads((root/"agent-a-spatial-forecast.json").read_text())["families"]
truth=json.loads((reveal/"sealed-truth-and-stage.json").read_text(),object_pairs_hook=noduplicates)
assert truth["lane"]=="PROBE-0002" and truth["agent"]=="B" and not truth["rehearsal"]
assert set(truth["families"])==set(frozen)
stages={};matched=[]
for fam,s in sorted(truth["families"].items()):
    wanted=set(frozen[fam]["order"])
    benches={k.split("-")[0] for k in wanted}
    assert len(wanted)==48 and set(s["benches"])==benches
    for bench,r in sorted(s["benches"].items()):
        wil={k for k in wanted if k.split("-")[0]==bench}
        assert len(wil)==8 and set(r["pair"])==wil and set(r["stage_counts"])==wil
        bypair=defaultdict(list)
        for k in sorted(wil):
            n=r["stage_counts"][k]
            if k in stages or (type(n) is not int and n is not None):raise ValueError(k)
            stages[k]=n
            bypair[r["pair"][k]].append(k)
        assert len(bypair)==4 and all(len(p)==2 for p in bypair.values())
        matched.extend(sorted(tuple(sorted(p)) for p in bypair.values()))
assert len(stages)==144 and len(matched)==72 and len({x for p in matched for x in p})==144
for name,head,rows in [("stages.csv",["label","stage_count"],sorted(stages.items())),("true_pairs.csv",["label_a","label_b"],matched)]:
    with (root/"revealed"/name).open("w") as f:
        w=csv.writer(f);w.writerow(head);w.writerows(rows)
print("Stage and source commitments verified. Generator archive members match all three released raw members.")
print("144 unique stage labels;",sum(x is None for x in stages.values()),"missing. 72 disjoint true pairs, four per bench.")
