"""Import the public scientific tasks into Beads and verify states and all blocking edges."""
from graphlib import TopologicalSorter
from pathlib import Path
import re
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
descriptions={node(row):row['github_family'] for row in rows}
evidence_path=Path(sys.argv[1]).with_name('public-evidence.csv')
with evidence_path.open(newline='', encoding='utf-8') as evidence_file:
    evidence=csv.DictReader(evidence_file)
    assert evidence.fieldnames==['public_step','public_record','digest_type','digest']
    for receipt in evidence:
        key=receipt['public_step']
        assert key in nodes
        assert receipt['public_record'].startswith('https://github.com/prabhatg/no-time-physics/')
        digits={'git-object':40, 'file-sha256':64}[receipt['digest_type']]
        assert re.fullmatch('[0-9a-f]{'+str(digits)+'}', receipt['digest'])
        descriptions[key]+='\n'+receipt['public_record']+' '+receipt['digest_type']+' '+receipt['digest']
falsifiers_path=Path(sys.argv[1]).with_name('public-falsifiers.csv')
with falsifiers_path.open(newline='', encoding='utf-8') as planning_file:
    planning=csv.DictReader(planning_file)
    assert planning.fieldnames==['public_step','areas','intervention','prediction']
    planned=set()
    for task in planning:
        key=task['public_step']
        assert key in nodes and key not in planned
        planned.add(key)
        descriptions[key]+='\n'+task['areas']+'. '+task['intervention']+' '+task['prediction']
expected_edges=set()
for row in rows:
    key=node(row)
    bd('create',key,'--id',bead_id(key),'-d',descriptions[key],'--silent')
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
assert {r['title']:r['description'] for r in stored}==descriptions, 'Restored evidence references differ'
print(f'Verified {len(nodes)} public steps, {len(edges)} blocking edges, every status and receipt, and {len(planned)} next investigations.')
