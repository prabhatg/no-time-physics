"""Verify the distribution, then expand its 100 original ZIPs for offline browsing.

Extract the outer collection into a new directory before running this script there.
The external SHA-256 of the download is published in docs/B198-B217-download.sha256.
"""
import argparse
import hashlib
from pathlib import Path
import re
import zipfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def safe(name):
    p=Path(name)
    if not p.parts or p.is_absolute() or '..' in p.parts or '\\' in name:
        raise ValueError(f'Unsafe member {name!r}')
    return p


def entries(text):
    result={}
    for line in text.splitlines():
        digest,name=line.split('  ',1)
        safe(name)
        if not re.fullmatch('[0-9a-f]{64}',digest) or name in result:raise ValueError(line)
        result[name]=digest
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path,nargs='?',default=Path('.'))
    args=parser.parse_args()
    root=args.root.resolve()
    outer=entries((root/'SHA256SUMS').read_text())
    for name,expected in outer.items():
        if sha((root/name).read_bytes())!=expected:raise ValueError(name)
    ids={f'T{i}' for i in range(520,570)}|{f'G{i}' for i in range(583,633)}
    originals={f'project/{i}_experiment.zip' for i in ids}
    if {p for p in outer if p.endswith('_experiment.zip')}!=originals:raise ValueError('Incomplete collection')
    for sid in sorted(ids):
        archive=root/f'project/{sid}_experiment.zip'
        dest=root/'experiments'/sid
        with zipfile.ZipFile(archive) as source:
            names=source.namelist()
            check=entries(source.read('SHA256SUMS').decode())
            if len(names)!=len(set(names)) or set(names)!=set(check)|{'SHA256SUMS'}:raise ValueError(archive)
            for name in names:
                path=dest/safe(name)
                content=source.read(name)
                if name in check and sha(content)!=check[name]:raise ValueError(name)
                path.parent.mkdir(parents=True,exist_ok=True)
                if path.exists() and path.read_bytes()!=content:raise ValueError(f'Conflicting file {path}')
                path.write_bytes(content)
                mode=source.getinfo(name).external_attr>>16
                if mode&0o111:path.chmod(0o755)
    print('Verified collection; all 100 original study directories available under experiments/.')


if __name__=='__main__':main()
