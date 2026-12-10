"""Portable public projection of Beads JSONL. Never copy a local database."""
import json,sys
from pathlib import Path
def load(file):
    rows={}
    for line in Path(file).read_text().splitlines():
        item=json.loads(line)
        row={k:item[k] for k in ('id','title','description','issue_type','priority','status','close_reason','labels','external_ref') if k in item}
        if item.get('dependencies'):
            row['dependencies']=sorted([{k:e[k] for k in ('issue_id','depends_on_id','type')}
               for e in item['dependencies']],key=lambda x:x['depends_on_id'])
        rows[item['id']]=row
    return rows
if __name__=='__main__':
    data=load(sys.argv[1])
    if len(sys.argv)==2:
        for k in sorted(data): print(json.dumps(data[k],ensure_ascii=False,separators=(',',':')))
    else:
        other=load(sys.argv[2])
        assert data==other,[k for k in data if data[k]!=other.get(k)][:10]
        print('Restored',len(data),'tasks and',sum(len(x.get('dependencies',[])) for x in data.values()),'edges.')
