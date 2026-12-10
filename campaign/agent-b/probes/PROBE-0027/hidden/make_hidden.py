"""PROBE-0027 · draw the sealed world and commit to it.  Usage: python3 make_hidden.py <vault dir> <commitment.json>
The world is drawn with the operating system's random source and written only to the vault.  The public commitment is
SHA-256 of a random salt followed by the canonical JSON of the world.  Agent B does not open the vault file."""
import hashlib, json, pathlib, random, secrets, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "apparatus"))
import world

if __name__ == "__main__":
    vault, public = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); vault.mkdir(parents=True, exist_ok=True)
    h = world.draw_hidden(random.SystemRandom()); body = json.dumps(h, sort_keys=True).encode(); salt = secrets.token_hex(32)
    (vault / "hidden.json").write_bytes(body); (vault / "hidden.salt").write_text(salt)
    json.dump(dict(what="SHA-256 of the salt (hex text) followed by the canonical JSON of the sealed world", sha256=hashlib.sha256(salt.encode() + body).hexdigest(), bytes=len(body)),
              open(public, "w"), indent=1)
    print("sealed; commitment written")
