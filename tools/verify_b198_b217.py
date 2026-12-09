"""Verify the B198–B217 distribution and regenerate each original from clean inputs.

Run from a checkout or an extracted collection. In a collection use --expand to
also install the archived study directories at the paths linked by the reports.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import zipfile

from replay_original_archive import replay


def sha(data):
    return hashlib.sha256(data).hexdigest()


def groups():
    t,g = 520,583
    for batch in range(198,218):
        count = 3 if batch%2 == 0 else 2
        yield batch,[f'T{i}' for i in range(t,t+count)]+[f'G{i}' for i in range(g,g+5-count)]
        t += count
        g += 5-count


def verify(root,batch,sid,expected,expand):
    archive=root/f'project/{sid}_experiment.zip'
    item=replay(archive,expected)
    with zipfile.ZipFile(archive) as src:
        names=src.namelist()
        if len(names)!=len(set(names)):
            raise ValueError(f'{sid}: duplicate members')
        loose=root/'experiments'/sid
        if expand and not loose.exists():
            loose.mkdir(parents=True)
            src.extractall(loose)
        if loose.exists():
            for name in names:
                if src.read(name)!=(loose/name).read_bytes():
                    raise ValueError(f'{sid}: loose and archived {name} differ')
        h=json.loads(src.read('archive-history.json'))
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp)
            bundle=dest/'scoped.bundle'
            bundle.write_bytes(src.read('history.bundle'))
            clone=dest/'clone'
            subprocess.run(['git','clone','-q',str(bundle),str(clone)],check=True)
            def git(*args):
                return subprocess.check_output(['git','-C',str(clone),*args])
            git('fsck','--strict','--no-progress')
            lineage=git('rev-list','--reverse','HEAD').decode().split()
            assert len(lineage)==h['commits'] and lineage[0]==h['freeze'] and lineage[-1]==h['head'] and len(lineage)>1
            baseline=set(git('ls-tree','-r','--name-only',lineage[0]).decode().splitlines())
            assert not baseline.intersection({'summary.json','scores.csv','scores.json','result.md'})
            assert h['forecasts'] and 'protocol.md' in baseline
            for filename in ['protocol.md',*h['forecasts']]:
                assert filename in baseline and git('show',h['freeze']+':'+filename)==src.read(filename)
                assert not git('log','--format=%H',h['freeze']+'..'+h['head'],'--',filename).strip()
            extra_freezes=[]
            for protocol in names:
                if not protocol.endswith('/protocol.md') or protocol in baseline:
                    continue
                parent=Path(protocol).parent
                forecasts=[name for name in names if Path(name).parent==parent and 'forecast' in Path(name).stem and Path(name).suffix in {'.json','.csv'}]
                if not forecasts:raise ValueError(f'{sid}: missing extension forecast in {parent}')
                frozen=git('log','--reverse','--format=%H','--',protocol).decode().splitlines()[0]
                pinned=set(git('ls-tree','-r','--name-only',frozen).decode().splitlines())
                for name in [protocol,*forecasts]:
                    assert name in pinned and git('show',frozen+':'+name)==src.read(name)
                results=[name for name in names if Path(name).parent==parent and (Path(name).stem.startswith('score') or Path(name).name=='readings.json') and Path(name).suffix in {'.csv','.json'}]
                assert results and not set(results).intersection(pinned)
                scored=git('log','--reverse','--format=%H','--',results[0]).decode().splitlines()[0]
                git('merge-base','--is-ancestor',frozen,scored)
                extra_freezes.append(dict(directory=str(parent),freeze=frozen,first_score=scored,forecasts=forecasts))
            if extra_freezes:item['extension_histories']=extra_freezes
            item['protocol_sha256']=sha(src.read('protocol.md'))
            item['forecast_sha256']={p:sha(src.read(p)) for p in h['forecasts']}
            item['history_commits']=len(lineage)
            item['kind']=json.loads(src.read('summary.json'))['kind']
    return dict(item,batch=batch,experiment=sid,status='pass')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path,nargs='?',default=Path('.'))
    parser.add_argument('--out',required=True,type=Path)
    parser.add_argument('--expand',action='store_true')
    parser.add_argument('--jobs',type=int,default=4)
    parser.add_argument('--first',type=int,default=198)
    parser.add_argument('--last',type=int,default=217)
    args=parser.parse_args()
    if not 198<=args.first<=args.last<=217 or args.jobs<1:
        parser.error('Invalid batch range or worker count')
    root=args.root.resolve()
    args.out.mkdir(parents=True,exist_ok=True)
    with ThreadPoolExecutor(args.jobs) as workers:
        for batch,ids in groups():
            if not args.first<=batch<=args.last: continue
            lines=(root/f'docs/B{batch}_checksums.sha256').read_text().splitlines()
            manifest=dict(line.split('  ',1)[::-1] for line in lines)
            required=[f'project/{sid}_experiment.zip' for sid in ids]
            if set(required)!=set(manifest) or len(lines)!=5: raise ValueError(f'B{batch}: incomplete checksums')
            work=[workers.submit(verify,root,batch,sid,manifest[name],args.expand) for sid,name in zip(ids,required)]
            rows=[future.result() for future in work]
            (args.out/f'B{batch}.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows))
            print(f'B{batch} verified {len(rows)} original archives and scoped histories',flush=True)


if __name__=='__main__':
    main()
