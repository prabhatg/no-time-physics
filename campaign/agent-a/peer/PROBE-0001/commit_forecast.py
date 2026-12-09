"""Commit an already prepared private A forecast; print only the public hash."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets

DOMAIN = b"no-time-physics/PROBE-0001/Agent-A/case-forecast/v1\0"


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                       allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("forecast",type=Path)
    parser.add_argument("private_output",type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    args.private_output.mkdir(mode=0o700,parents=True,exist_ok=False)
    payload = canonical(json.loads(args.forecast.read_text()))
    salt = secrets.token_bytes(32)
    digest = hashlib.sha256(DOMAIN + salt + payload).hexdigest()
    (args.private_output / "salt-32.bin").write_bytes(salt)
    (args.private_output / "forecast.canonical.json").write_bytes(payload)
    public = {"lane":"Agent A","peer_owner":"Agent B","study":"PROBE-0001",
              "scheme":"SHA256(ASCII(no-time-physics/PROBE-0001/Agent-A/case-forecast/v1) || 0x00 || 32 raw salt bytes || canonical forecast file bytes)",
              "algorithm":"SHA-256","commitment":digest}
    (args.private_output / "commitment.public.json").write_text(json.dumps(public,indent=2)+"\n")
    print(json.dumps(public,indent=2))
