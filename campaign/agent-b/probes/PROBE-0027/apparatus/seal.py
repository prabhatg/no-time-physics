"""PROBE-0027 · commit the parts of the issued record with independent salts.
Usage: python3 seal.py <vault dir> <commitments.json> <name=path> [<name=path> ...]
For each part: SHA-256 of a fresh salt (hex text) followed by the file's bytes.  Salts go to the vault; a part is
opened by publishing the file and its salt."""
import hashlib, json, pathlib, secrets, sys

if __name__ == "__main__":
    vault = pathlib.Path(sys.argv[1]); vault.mkdir(parents=True, exist_ok=True); out, salts = {}, {}
    for item in sys.argv[3:]:
        name, path = item.split("=", 1); salt = secrets.token_hex(32); data = pathlib.Path(path).read_bytes()
        out[name] = dict(sha256=hashlib.sha256(salt.encode() + data).hexdigest(), bytes=len(data)); salts[name] = salt
    json.dump(salts, open(vault / "part-salts.json", "w"), indent=1); json.dump(out, open(sys.argv[2], "w"), indent=1, sort_keys=True)
    print("committed", sorted(out))
