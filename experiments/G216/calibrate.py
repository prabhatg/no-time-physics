from common import *
def fit():
 s=SHORT
 d=json.loads(Path('short-records.json').read_text())['strong_contact']
 q=d['store_before_quanta']-d['store_after_quanta']
 obs=[]
 for r in read('meter-raw.csv'):
  def G(tag):return (float(r[tag+'_force_over_mass_lo'])-float(r[tag+'_force_over_mass_hi']))/float(r[tag+'_arm'])
  obs.append(G('after')-G('before'))
 mean=float(np.mean(obs));se=SIG/math.sqrt(len(obs))
 def contrast(k):return S(s['m']-drop(k,q,s),s)-S(s['m'],s)
 def fit_at(v):return brentq(lambda k:contrast(k)-v,0.,.018)
 k=fit_at(mean);lo=fit_at(mean+1.96*se);hi=fit_at(mean-1.96*se)
 rawfile=Path('meter-raw.csv').read_bytes();up=Path('short-records.json').read_bytes()
 dump('source-meter.json',dict(schema='b51-source-meter-v1',unit='c^4 R0/G per G206 work quantum',provider_experiment='B47 G206',
   provider_sha256=hashlib.sha256(up).hexdigest(),raw_filename='meter-raw.csv',raw_sha256=hashlib.sha256(rawfile).hexdigest(),
   short_geometry=s,work_quanta=q,bond_quanta=d['bond_after_quanta']-d['bond_before_quanta'],heat_quanta=d['heat_received_quanta'],
   shot_count=len(obs),observed_mean=mean,shot_sigma=SIG,mean_sigma=se,fit=dict(energy_per_quantum=k,sigma=(hi-lo)/3.92,ci95=[lo,hi]),
   null_sigma=(contrast(0)-mean)/se,double_sigma=(contrast(2*k)-mean)/se))
if __name__=='__main__':fit()
