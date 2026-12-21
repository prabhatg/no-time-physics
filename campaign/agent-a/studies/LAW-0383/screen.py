from pathlib import Path
import csv,re,collections
rows=list(csv.reader(Path('../LAW-0382/history.tsv').open(),delimiter='\t'))[1:]
rows.append(['LAW-0382','campaign/agent-a/studies/LAW-0382/README.md','','','BD inverse thinning conditional mean and fixed resolution variance, SJ state contact cost, passive channel'])
assert [r[0] for r in rows]==['LAW-%04d'%i for i in range(1,383)]
lines=Path('../../../../docs/evidence-law-0382.md').read_text().splitlines()
tags={"wave":r"link|smear|sprinkl|spectr|continuum|diamond|SJ|Sorkin|pole|positive|massless|layer|Klein|Green|wave|propagat|commut","elimination":r"coarse|schur|eliminat|decimat|projecti|refin|marginal|resolut|retarded|triangul|propagat|inverse|composition","noise":r"noise|covarian|fluctuat|hidden|gauss|intensity|thermal|echo|coherence|splitter","spectrum":r"threshold|charged|decoupl|vectorlike|adjoint|unif|fermion|color|colou|sterile|portal","boundary":r"quartic|Higgs|gauge|QCD|boundary|cutoff|renormal|Planck|census|anomal","gravity":r"grav|fifth.force|yukawa|tidal|torsion|geodesic|newton","order":r"causal|duration|ruler|count|clock|pitch|conformal","scale":r"scale|dilat|similar|rescal|dimensionless|feedback|density","transfer":r"pulse|recoil|interfer|transfer|source|momentum|mirror|force|wavefront|range","record":r"gain|identifi|loss|coherence|phase|field|thermal"}
with open('history.tsv' ,'w') as out:
 print('id\tpath\tindex lines\tmatches\tprior summary',file=out)
 for key,path,_,_,context in rows:
    relevant=[l for l in lines if key in l]
    data=context+' '+' '.join(relevant)
    fields=[k for k,v in tags.items() if re.search(v,data,re.I)]
    print(key,path,len(relevant),','.join(fields) or 'other',context,sep='\t',file=out)
