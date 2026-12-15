import Std
namespace Glue
set_option maxHeartbeats 800000
-- Masses a,b,d over a common positive integer denominator n.
-- R/n = r and K/n = ⟨chirality⟩ / √3.
theorem spin (a b d n R : Int)
    (h : a+b+d=n) (j : a-b-d= -3*R) :
    2*a=n-3*R ∧ 2*(b+d)=n+3*R := by omega
theorem feasible (a b d n R : Int)
    (h : a+b+d=n) (j : a-b-d= -3*R)
    (p : 0≤a) (q : 0≤b) (r : 0≤d) :
    -n≤3*R ∧ 3*R≤n := by omega
theorem chiral (a b d n R K : Int)
    (h : a+b+d=n) (j : a-b-d= -3*R)
    (p : K=2*(b-d)) (q : 0≤b) (r : 0≤d) :
    -(n+3*R) ≤ K ∧ K ≤ n+3*R := by omega
theorem saturate (a b d n R K : Int)
    (h : a+b+d=n) (j : a-b-d= -3*R)
    (p : K=2*(b-d)) :
    (K=n+3*R ↔ d=0) ∧ (K= -(n+3*R) ↔ b=0) := by omega
theorem decoder (x y n : Int) (h : x+y≥n) : 2*x≥n ∨ 2*y≥n := by omega
theorem twoSector (m n : Int) (h : m+n>0) (g : m-n=m+n) : n=0 ∧ m>0 := by omega
theorem corners (u v a b : Int) (h : a=u+v) (k : b=u-v) :
    a-b=2*v ∧ a+b=2*u := by omega
theorem gaussian (c v n : Int) (h : v-c≥n) (j : v+2*c≥n) :
    v+c≥n ∧ v≥n ∧ 2*c≥n-v ∧ c≤v-n := by omega
#print axioms spin
#print axioms feasible
#print axioms chiral
#print axioms saturate
#print axioms decoder
#print axioms twoSector
#print axioms corners
#print axioms gaussian
end Glue
