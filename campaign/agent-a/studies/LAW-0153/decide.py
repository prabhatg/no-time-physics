"""Join independently evaluated supports and source rows."""
from paths import *
def main():
 w=write('decision','row model pattern rankU rankD cutTypesAndH1 minRankPreservingCut singletOnlyAll minOddTypes ifExternalMatterParity deckWilson genericAmbient inheritedAfterFullRanks supportsAtGeneric firstObstruction status')
 upper={r['row']:r['pattern'] for r in read('rows')}
 parents={r['pattern']:r for r in read('patterns')}
 local={(r['pattern'],frozenset(r['active'].split('.'))) for r in read('supports')}
 rival=set();options=co.defaultdict(list)
 for item in read('independent/supports'):
  for row in item['rows'].split():
   k=(upper[row],frozenset(item['active'].split()))
   rival.add(k);options[row].append(item)
 assert local==rival and len(local)==376
 total=0;bad=0
 for r,a,b,p in zip(read('rows'),read('inputs'),read('singlets'),read('physical/descent'),strict=True):
  i=r['row'];g=r['pattern']
  assert all(x['row']==i and x['model']==r['model'] for x in [a,b,p])
  assert p['twists']==a['equiv']
  s={q.split('=')[0]:int(q.split('=')[1]) for q in a['invariantMultiplicity'].split()}
  if b['testedEdge']!='-':
   e=b['testedEdge']
   s[e]=int(b['h1']);s[e[::-1]]=int(b['h1Reverse'])
  real={k for k,v in s.items() if v}
  assert sorted(real)==b['genericActive'].split()
  variants=options[i]
  assert len(variants)==int(parents[g]['bothRank3'])
  full,=[t for t in variants if t['all']=='1']
  viable=[t for t in variants if set(t['active'].split())<=real]
  total+=len(viable)
  assert bool(viable)==(b['genericUp']=='3')
  bad+=not viable
  assert r['minCut']=='1'
  info=' '.join(e+'='+str(s[e]) for e in r['minCuts'].split())
  w([i,r['model'],g,b['genericUp'],b['genericDown'],info,'NONE',full['minimum'],full['oddZ2'] or '-', '0 singlets / independent input','same doublet','no hit','diagonal only' if viable else 'no full ranks',len(viable),'replacement' if viable else 'missing up dressing','CONDITIONAL generic / VERIFIED test'])
 print('VERIFIED matched all supports',len(local),'generic weighted',total,'generic rank failures',bad)
if __name__=='__main__':main()
