import Std
namespace Gate
-- K stands for the difference between the two doubled anomaly sums, a multiple of n.
theorem charge (q H K : Int) (y : H=2-2*q)
    (eq : 12*(q-1)+6-(12*(q-1)+4+2*(H-1))=K) :
    K=4*q ∧ 2-4*q=2-K ∧ 2-2*H=K-2 := by omega
theorem forcedLinear (d K : Int) (eq : d=2-K) : d-2 = -K := by omega
theorem forbidden (d h K : Int) (a : d=2-K) (b : h=K-2) :
    2*d-2+2*K=2 ∧ d+h-2= -2 ∧ 2*h-2-2*K= -6 := by omega
theorem noDivisor (n t : Int) (hn : n>2) : n*t ≠ 2 := by
  by_cases ht : 0<t
  · have hp := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) (show 0 ≤ n by omega)
    omega
  · have hp := Int.mul_le_mul_of_nonneg_left (show t ≤ 0 by omega) (show 0 ≤ n by omega)
    omega
theorem pair (h d K : Int) (a : d=2-K) (b : h=K-2) : d+K=2 ∧ h+4-K=2 := by omega
theorem isolate (d h u v c b : Int) (a : d=0) (e : h=0) (f : u+c=0)
    (g : v+b+2*h=0) : d=0 ∧ h=0 ∧ u= -c ∧ v= -b := by omega
theorem oddDelta (c d : Int) (eq : c=d) : c-d=0 := by omega
theorem anomaly (k : Int) :
    (6*(2*k+1)+3*(8+2*(2*k+1)))%8=4 ∧
    (12*(2*k+1)+8+4*(2*k+1))%8=0 := by omega
theorem jets (p r : Nat) (h : 21≤r) (u : r≤p) (bound : p≤21) :
   r=21 ∧ p=21 := by omega
theorem lift (x y : Int) (x1 : x%3=(2*x)%3) (y1 : y%3=(2*y)%3) :
   x%3=0 ∧ y%3=0 := by omega
#print axioms charge
#print axioms forcedLinear
#print axioms forbidden
#print axioms noDivisor
#print axioms pair
#print axioms isolate
#print axioms oddDelta
#print axioms anomaly
#print axioms jets
#print axioms lift
end Gate
