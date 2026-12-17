import Std
namespace Cone

-- A bound on diagonal velocities suffices for the entire cube.
-- Integer numerators after clearing denominators, a_i=3d_i², b_i=4v²(1+3f_i).
theorem triple (a b c u v w : Int) (i : a ≤ u) (j : b ≤ v) (k : c ≤ w) :
    a+b+c ≤ u+v+w := by omega

-- Longitudinal telescoping current on a cubic lattice.
theorem ward (u v w x y z : Int) :
    (x-u)+(y-v)+(z-w) = (1+x+y+z)-(1+u+v+w) := by omega

-- Normalized pole and contact do not exhaust the static exchange.
-- R=sum of pair weights, a=sum R_i/(S_i-z), b=sum R_i/(S_i-z)^2
theorem missing (r a b z : Int) :
    r*(a+z*b)-(r+z*a)*a = z*(r*b-a*a) := by
  simp only [Int.mul_sub, Int.mul_add, Int.add_mul, Int.mul_left_comm, Int.mul_assoc, Int.mul_comm]
  omega

theorem variance (a b : Int) :
    a*a+b*b-(a*b+b*a)=(a-b)*(a-b) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm]
  omega

-- S is a spectral level, t a common floor. y is a proposed lower pole.
theorem compare (s t x y : Int) (h : t ≤ s) (g : y ≤ x) :
   (t-x)*(s-y) ≤ (s-x)*(t-y) := by
  have e := Int.mul_nonneg (show 0 ≤ s-t by omega) (show 0 ≤ x-y by omega)
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm] at e ⊢
  omega

-- Aggregation of the common factor on any finite positive measure.
theorem aggregate (l : List (Nat × Nat)) (p q : Nat)
    (h : ∀ i ∈ l, p*i.1 ≤ q*i.2) :
    p*(l.map Prod.fst).sum ≤ q*(l.map Prod.snd).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have x := h a (by simp)
    have y := ih (fun i g => h i (by simp [g]))
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    omega

#print axioms triple
#print axioms ward
#print axioms missing
#print axioms variance
#print axioms compare
#print axioms aggregate
end Cone
