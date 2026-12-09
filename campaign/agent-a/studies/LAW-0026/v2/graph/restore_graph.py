"""Import the public scientific tasks into Beads and verify states and all blocking edges."""
from graphlib import TopologicalSorter
import csv
import json
import subprocess
import sys

def bd(*args):
    return subprocess.check_output(['bd', '--no-daemon', '--actor', 'Campaign restore', *args], text=True).strip()

def bead_id(key):
    return 'pub-' + key.lower().replace('/', '-')

def node(row):
    return row['lane'] + '/' + row['public_step']

with open(sys.argv[1], newline='', encoding='utf-8') as f:
    reader=csv.DictReader(f)
    assert reader.fieldnames == ['github_family','lane','public_step','state','depends_on']
    rows=list(reader)

nodes={node(row) for row in rows}
assert len(nodes)==len(rows)
expected_edges=set()
for row in rows:
    key=node(row)
    bd('create',key,'--id',bead_id(key),'-d',row['github_family'],'--silent')
    for dep in filter(None,row['depends_on'].split('|')):
        assert dep in nodes and dep!=key
        expected_edges.add((bead_id(key),bead_id(dep)))
for child,parent in sorted(expected_edges):
    bd('dep','add',child,parent)
ordering=TopologicalSorter()
for row in rows:
    ordering.add(node(row), *filter(None, row['depends_on'].split('|')))
by_key={node(row):row for row in rows}
for key_name in ordering.static_order():
    row=by_key[key_name]
    key=bead_id(key_name)
    state=row['state']
    assert state in {'open','closed','in_progress','blocked'}
    if state=='closed':
        bd('close',key,'--reason','Completed public scientific step')
    elif state=='in_progress':
        bd('update',key,'--claim')
    elif state=='blocked':
        bd('update',key,'--status','blocked')

stored=[json.loads(line) for line in bd('export').splitlines()]
expected_states={bead_id(node(row)): row['state'] for row in rows}
assert {r['id']:r['status'] for r in stored}==expected_states, 'Beads state or node mismatch'
edges={(r['id'],d['depends_on_id']) for r in stored for d in r.get('dependencies',[]) if d['type']=='blocks'}
assert edges==expected_edges, 'Public blocking edges differ'
print(f'Verified {len(nodes)} public steps, {len(edges)} blocking edges, and every task state.')
