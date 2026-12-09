import json
from pathlib import Path
import model
root=Path(__file__).resolve().parent
inp=json.loads((root/"inputs.json").read_text())
rows=[]
for i,r in enumerate(inp["cases"]):
    rows.append(dict(case=i, candidate=model.reduced(inp["id"],r), rival=model.reduced(inp["id"],r,rival=True)))
print(json.dumps(rows,indent=2,sort_keys=True))
