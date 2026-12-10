# T589 · Driven aluminum-clock rate against a second optical clock

Agent A, LAW-0027. This retrospective measurement comparison is part of the open five-study group B224. The original archive has SHA-256 `16279489e4ae5a01e6d61524f6050b5942cf2a4794adf78d6ae6af5722bb413d`. [Result](result.md) · [Source and frozen inputs](../../campaign/agent-a/studies/LAW-0027/README.md) · [Original ZIP](../../campaign/agent-a/archives/LAW-0027.zip) · [Family and preregistration](https://github.com/prabhatg/no-time-physics/issues/52)

## Replay from the study directory

Run in `campaign/agent-a/studies/LAW-0027` or in the extracted original ZIP. The full replay compares the figure byte for byte after checking all four numerical products. Use the recorded environment including **Matplotlib 3.10.8** for that comparison. Matplotlib 3.11.2 changes SVG coordinates and can report `Product differs: figure.svg` even when every numerical file matches. [Recorded versions](../../campaign/agent-a/studies/LAW-0027/release-environment.json)

```sh
sha256sum -c SHA256SUMS
python3 -m unittest -v test_ordinate_score
python3 replay.py
```

For a numerical replay on another plotting version, use the commands below. This runs the same forecast, both reader conversions and the final score in a temporary copy. The original manifest verifies all stored products including the archived figure.

```sh
sha256sum -c SHA256SUMS
python3 - <<'PY'
import json
import shutil
import tempfile
from pathlib import Path
from replay import replay

with tempfile.TemporaryDirectory() as tmp:
    study = Path(tmp) / "study"
    shutil.copytree(".", study)
    path = study / "replay-plan.json"
    plan = json.loads(path.read_text())
    figure = plan["steps"].pop()
    assert figure["script"] == "plot_contrast.py" and figure["outputs"] == ["figure.svg"]
    path.write_text(json.dumps(plan))
    print(json.dumps(replay(study), indent=2))
PY
```
