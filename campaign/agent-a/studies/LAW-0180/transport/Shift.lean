import Std
namespace Charge
theorem continuity (q e a : Int) : (q+e)+(a-e)=q+a := by omega
theorem harmonic (q h : Int) : (q-h)+h=q := by omega
theorem reverse (q h : Int) : q+h-h=q := by omega
theorem elastic (x d : Int) (h : 0<x) (k : x<d) (s : Int)
    (j : 4*s=x) : 0<2*s ∧ 4*s<d := by omega
theorem dark (a b c d : Int) (h : c=d) : a+b+c=a+b+d := by omega
theorem strict_gap (h p : Int) (a : h≤17955) (b : p≥18144) : p-h≥189 := by omega
theorem previous (w u v : Int) (h : w=u+v) : w-u=v := by omega
theorem excess (b w x : Int) (t : w+x=0) (h : -b≤x) : w≤b := by omega
theorem oddBound (x y r : Int) (h : -r≤x-y) (a : x-y≤r) : y-r≤x ∧ x≤y+r := by omega
#print axioms continuity
#print axioms harmonic
#print axioms reverse
#print axioms elastic
#print axioms dark
#print axioms strict_gap
#print axioms previous
#print axioms excess
#print axioms oddBound
end Charge
