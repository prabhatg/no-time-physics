"""Score the predeclared single oriented difference per paired setting."""
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parent
d = json.loads((root / "design.json").read_text())
forecast = json.loads((root / "forecasts.json").read_text())
observed = json.loads(Path(sys.argv[1]).read_text())
results = {}
for row in d["cases"]:
    case = row["id"]
    data = observed[case]
    contrasts = []
    for ori in d["orientation_labels"]:
        rec = data["records"][ori]
        assert rec["gauge_residual"] < 1e-12
        bright, dark, lost = rec["counts"]
        assert bright+dark+lost == rec["issued"] == d["issues_per_orientation"]
        contrasts.append((bright-dark)/rec["issued"])
    if not row.get("identity"):
        for key,h in data["subset_histograms"].items():
            assert h["min"] == h["max"] and h["distinct"] == 4**len(key.split(","))
    diff = (contrasts[0]-contrasts[1])/2
    results[case] = {"difference":diff,"oriented_signed":contrasts,"models":{}}
    for m, pred in forecast[case].items():
        residual = diff - pred["difference"]
        results[case]["models"][m] = {"residual":residual,"within":abs(residual)<=d["absolute_tolerance"]}
print(json.dumps(results,indent=2))
