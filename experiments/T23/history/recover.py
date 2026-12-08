"""Rebuild the two original Git commits from the files in this experiment."""
from pathlib import Path
import argparse
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent
COMMITS = [('protocol','bafc3ea44acc856acf4e85f4b3edfdedb2497c31'),
           ('forecast','e30f5040435d81ad65c255134bc5fdb45c50cf4b')]

def restore(dest):
    subprocess.run(['git','init','-q',str(dest)],check=True)

    def git(*args, data=None):
        return subprocess.check_output(['git','-C',str(dest),*args],input=data).decode().strip()

    for stage, expected in COMMITS:
        listing = (HERE / (stage + '.tree.txt')).read_bytes()
        for row in listing.decode().splitlines():
            meta,name = row.split('\t')
            _, kind, sha = meta.split()
            assert kind == 'blob' and Path(name).name == name
            file = SOURCE / 'original_display' / name
            if not file.exists():
                file = SOURCE / name
            assert git('hash-object','-w','--stdin',data=file.read_bytes()) == sha, name
        metadata = (HERE / (stage + '.commit.txt')).read_bytes()
        tree = metadata.splitlines()[0].decode().split()[1]
        assert git('mktree',data=listing) == tree
        assert git('hash-object','-t','commit','-w','--stdin',data=metadata) == expected
    git('update-ref','refs/heads/original-T23',COMMITS[-1][1])
    print('Verified original T23 protocol and forecast commits',COMMITS[-1][1])

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--destination',type=Path)
    destination = parser.parse_args().destination
    if destination is None:
        with tempfile.TemporaryDirectory(prefix='t23-history-') as tmp:
            restore(Path(tmp))
    else:
        destination.mkdir(parents=True,exist_ok=False)
        restore(destination.resolve())
