import sys
sys.path.insert(0,'.')
from ladder import solve
import io,contextlib,math,csv
def score(c):
 f=io.StringIO()
 with contextlib.redirect_stdout(f):solve(384,8,c,128)
 for row in csv.reader(f.getvalue().splitlines()):
  if row[4]=='1.0' and row[6]=='ret':
   t=float(row[8]);e=float(row[10])
   if row[5]=='0':E=e
   if row[5]=='2':
    s=(t-e)/(math.sqrt(8)-math.hypot(E,2));print(c,s,flush=True);return s
a=score(10000);b=score(9900);c=round(10000-100*(a-1)/(a-b));d=score(c)
r=round(c-(c-10000)*(d-1)/(d-a));score(r)
