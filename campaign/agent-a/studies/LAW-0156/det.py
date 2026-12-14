"""Regenerate Lean kernel checks of all 72 projected determinants modulo a split prime."""
from pairing import *
p=10009
root=next(k for k in range(2,p) if pow(k,3,p)==1)
def modq(x):
 from fractions import Fraction
 a,b=map(Fraction,pair(x))
 return sum(t.numerator*pow(t.denominator,-1,p)*r for t,r in [(a,1),(b,root)])%p
print("""import Std
namespace Rank156
set_option maxRecDepth 8192
set_option maxHeartbeats 4000000
def good (a b c d e f g h i : Int) : Bool :=
  (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)) % 10009 != 0
""")
print('theorem root : ((',root,': Int)^2 +',root,'+1)%10009=0 := by decide +kernel')
print('#print axioms root')
for t in chars[1:]:
 print('-- Projected product with output character',t,'inputs in lexicographic order.')
 name='block'+''.join(map(str,t))
 print('theorem',name,':')
 for j,h in enumerate(chars):
  U=tensor(special,h,plus(t,opp(h)))
  assert modq(U.det())
  print('    good',*(modq(a) for row in U.to_list() for a in row),'= true',('∧' if j<8 else ':= by decide +kernel'))
 print('#print axioms',name)
print('end Rank156')
