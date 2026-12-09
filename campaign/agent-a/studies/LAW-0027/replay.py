"""Re-create each declared product in a fresh temporary copy of this study."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def rel(name):
    p = Path(name)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        raise ValueError(f"Unscoped path: {name}")
    return p


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(root):
    plan = json.loads((root/"replay-plan.json").read_text())
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               MKL_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1", MPLBACKEND="Agg",
               SOURCE_DATE_EPOCH="946684800", TZ="UTC", LC_ALL="C")
    with tempfile.TemporaryDirectory(prefix="law-replay-") as tmp:
        work = Path(tmp)/"study"
        shutil.copytree(root, work, ignore=shutil.ignore_patterns(".git", "__pycache__"))
        env["MPLCONFIGDIR"] = str(Path(tmp)/"mpl")
        products = []
        for entry in plan["steps"]:
            script = rel(entry["script"])
            outputs = [rel(p) for p in entry["outputs"]]
            if not outputs:
                raise ValueError(f"No reproducibility comparison for {script}")
            for p in outputs:
                (work/p).unlink(missing_ok=True)
            command = [sys.executable, str(script), *entry.get("args", [])]
            stdout = entry.get("stdout")
            if stdout:
                p = rel(stdout)
                if p not in outputs:
                    raise ValueError("stdout must be one of the verified outputs")
                with (work/p).open("wb") as out:
                    subprocess.run(command, cwd=work, env=env, stdout=out, check=True)
            else:
                subprocess.run(command, cwd=work, env=env, stdout=subprocess.DEVNULL, check=True)
            for p in outputs:
                orig, new = root/p, work/p
                if not new.is_file() or new.read_bytes() != orig.read_bytes():
                    raise ValueError(f"Product differs: {p}")
                products.append({"path":p.as_posix(), "sha256":sha(orig)})
        if not products:
            raise ValueError("No replay steps")
    return {"status":"PASS", "comparison":"exact bytes from fresh output paths", "products":products}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    a = p.parse_args()
    print(json.dumps(replay(a.root.resolve()), indent=2))
