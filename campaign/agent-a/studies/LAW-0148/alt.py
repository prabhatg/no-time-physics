"""Use the last available chart vertex in both factors for the primitive solver.
Keep original representatives for specifying the free (closed) additions."""
import ambient as am
from functools import cache
@cache
def hom(x,a):
    neg=sum(1<<j for j in am.I if x[j]<0)
    chosen=0 if neg==15 else 1<<((15-neg).bit_length()-1)
    h=() if not a&chosen or a==chosen else ((a-chosen,am.sign((a&(chosen-1)).bit_count())),)
    ip=(15,) if neg==15 else ((1,2,4,8) if not neg and a==8 else ())
    return h,ip
am.hom=hom
import export
