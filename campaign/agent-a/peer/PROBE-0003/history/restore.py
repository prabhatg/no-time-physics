"""Offline restoration of the four-stage T582 scoped Git bundle from the original ZIP."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
from zipfile import ZipFile

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('original_zip',type=Path)
parser.add_argument('new_output_directory',type=Path)
args=parser.parse_args()
asset=Path(__file__).resolve().parent
meta=json.loads((asset/'provenance.json').read_text())
archive=args.original_zip.resolve()
out=args.new_output_directory.resolve()
pack=asset/'history-extra.pack'
if sha256(archive)!=meta['study_archive_sha256']:
    raise SystemExit('Original ZIP checksum mismatch')
if sha256(pack)!=meta['extra_pack_sha256']:
    raise SystemExit('History supplement checksum mismatch')
out.mkdir(parents=True,exist_ok=False)
bare=out/'scoped.git'
subprocess.run(['git','init','--bare','--quiet',str(bare)],check=True)
def git(*cmd,data=None):
    return subprocess.check_output(['git','--git-dir',str(bare),*cmd],input=data)
index=[]
seen=set()
with ZipFile(archive) as z:
    for member in z.infolist():
        if member.is_dir():
            continue
        name=member.filename
        if not name.startswith(meta['archive_prefix']):
            raise SystemExit('Unexpected ZIP member prefix')
        path=name[len(meta['archive_prefix']):]
        if not path or '..' in PurePosixPath(path).parts or path.startswith('/') or path in seen:
            raise SystemExit('Invalid ZIP member path')
        seen.add(path)
        oid=git('hash-object','-w','--stdin',data=z.read(member)).strip()
        index.append(b'100644 '+oid+b'\t'+path.encode()+b'\x00')
git('update-index','-z','--index-info',data=b''.join(index))
tree=git('write-tree').decode().strip()
if tree!=meta['release_subtree']:
    raise SystemExit('The assembled ZIP tree differs from the public release subtree')
git('index-pack','--stdin','--strict',data=pack.read_bytes())
git('update-ref','refs/heads/reconstructed',meta['tip'])
git('symbolic-ref','HEAD','refs/heads/reconstructed')
for stage in meta['snapshots']:
    oid=stage['reconstructed_commit']
    actual=git('rev-parse',oid+'^{tree}').decode().strip()
    count=len(git('ls-tree','-r','--name-only',oid).splitlines())
    if actual!=stage['original_subtree'] or count!=stage['file_count']:
        raise SystemExit('Scoped tree or member count mismatch at '+stage['stage'])
    print(stage['stage'],oid,actual,count)
git('fsck','--strict','--no-dangling')
bundle=out/'restored.bundle'
git('bundle','create',str(bundle),'refs/heads/reconstructed','HEAD')
git('bundle','verify',str(bundle))
print('release tree',tree,len(seen),'members')
print('restored.bundle SHA-256',sha256(bundle),'bytes',bundle.stat().st_size)
