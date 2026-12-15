import Std
namespace Winding

def eabs (e : Int) := max e (-e)
def cost (u v : Int) := eabs u + eabs v
theorem chamber (u v n : Int) (hu : u ≥ 0) (hv : v ≥ 0)
    (low : -u ≤ n) (high : n ≤ v) : cost (u+n) (v-n)=cost u v := by
    unfold cost eabs
    omega
theorem exitCost (f : Int) (h : f ≥ 0) :
    cost (f+(f+1)) (f-(f+1)) = cost f f + 2 := by
    unfold cost eabs
    omega
theorem conserved (e f g h i j k l : Int) :
    (e+i-l)+(f+j-i)+(g+k-j)+(h+l-k)=e+f+g+h := by omega
theorem splitting (u : Int) : eabs u = u + 2*max 0 (-u) := by
    unfold eabs
    omega
theorem aliasBound (delta p m t : Int) (hl : -m ≤ delta)
    (hh : delta ≤ m) (h : p ≥ m+t) (jump : Int) (alias : p ≤ eabs jump) :
    t ≤ eabs (delta+jump) := by
    unfold eabs at *
    omega
#print axioms chamber
#print axioms exitCost
#print axioms conserved
#print axioms splitting
#print axioms aliasBound
end Winding
