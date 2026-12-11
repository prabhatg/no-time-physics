#!/usr/bin/env python3
"""PROBE-0033 · run the frozen instrument on every public record of an issue.   Usage: python3 predictor/run.py design.json <public dir> <calls dir>"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import instrument
design = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
for f in sorted(pathlib.Path(sys.argv[2]).glob("public-*.json")):
    json.dump(instrument.analyse(design, json.load(open(f))), open(out / f.name.replace("public", "calls"), "w"), indent=1, sort_keys=True)
