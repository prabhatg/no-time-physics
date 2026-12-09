from pathlib import Path
import json,subprocess

def selection(batch,repo):
    refs={122:"G391",127:"G403",132:"T353",137:"T367"}
    rid=refs[batch]
    raw=subprocess.check_output(["git","-C",str(repo),"show",f"HEAD:experiments/{rid}/metrics.json"],text=True)
    val=json.loads(raw)["worst_competitor"]
    stress=val>.01
    opts={
        122: ("Resolved work redistribution in G391 selects a wall-stress versus fluid-pressure duplicate at fixed energy; weak discrimination would instead select a larger unpartitioned reference impulse.",
              [("pressure_pair_A",1.2,-1.1,1.3,2.6,2.1,.93,.02),("pressure_pair_B",1.2,-1.1,1.3,2.6,2.1,.02,.93)],
              [("drive_reference",1.2,1.4,1.3,2.6,2.1,.50,.40)]),
        127: ("If reduced matter/ring information changed a probe, add a pair with identical proper mass and stronger compactness but different radial pressure. Otherwise use a dilute prediction against the weak truncation.",
              [("compact_pair_A",1.05,-1.1,1.2,2.4,.20,.82,.13),("compact_pair_B",1.05,-1.1,1.2,2.4,.20,.13,.82)],
              [("dilute_repeat",1.05,-1.1,1.2,3.5,.035,.13,.82)]),
        132: ("A detectable echo dependence on preparation selects the same kick released in two epochs with fixed partitions to distinguish expansion work from endpoint data. Otherwise use an intermediate release.",
              [("matched_early",1.08,1.06,1.2,.47,.38,.49),("matched_late",1.08,1.06,1.2,.71,.38,.49)],
              [("matched_middle",1.08,1.06,1.2,.61,.38,.49)]),
        137: ("After a two-site coherence signal at identical one-site data, explicitly retain the empirical source-evolution degeneracy: a supernova rest duration that itself scales as 1+z exactly mimics the measured stretch in a model without propagation stretch. The published shape inference then requires the conventional matched-duration population assumption.",
              [],[]),
    }
    note,high,low=opts[batch]
    if batch==137 and not stress:note="The single-site marginal control remained adequate; use only the standard constant-duration source model and the time-independent rival."
    return f"{rid} measured maximum competitor error {val:.9g} (branch cutoff 0.01). {note}",high if stress else low
