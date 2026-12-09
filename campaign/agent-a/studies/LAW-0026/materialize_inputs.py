"""Copy the two hash-pinned public instrument snapshots from an existing project clone."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

def materialize(repo, output):
    root = Path(__file__).resolve().parent
    manifest = json.loads((root / 'public-instrument-sources.json').read_text())
    for local, source in manifest.items():
        name = Path(local)
        if name.is_absolute() or '..' in name.parts or name.parts[0] != 'instrument':
            raise ValueError('Unsafe manifest path: ' + local)
        spec = source['public_commit'] + ':' + source['source_path']
        blob = subprocess.check_output(['git', '-C', str(repo), 'show', spec])
        oid = hashlib.sha1(f'blob {len(blob)}\0'.encode() + blob).hexdigest()
        if oid != source['git_blob'] or hashlib.sha256(blob).hexdigest() != source['sha256']:
            raise ValueError('Public artifact differs from its manifest: ' + local)
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(blob)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    materialize(args.repo.resolve(), args.output.resolve())
