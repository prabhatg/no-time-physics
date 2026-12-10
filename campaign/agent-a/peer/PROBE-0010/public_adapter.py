#!/usr/bin/env python3
"""Adapt Agent B's archived comparison ledger to Agent A's frozen evaluator."""
import json
import pathlib
import sys
from independent_score import evaluate

cal=json.loads(pathlib.Path(sys.argv[1]).read_text())
public=json.loads(pathlib.Path(sys.argv[2]).read_text())
tables=public["comparisons"]
held={"2021":tables["CCM.M-K8.2021"],"2024":tables["CCM.M-K8.2024"]}
print(json.dumps(evaluate(cal,held),sort_keys=True,indent=2))
