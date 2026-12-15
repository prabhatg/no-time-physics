import Std

namespace Repeat

-- Both time orderings of the inverse response, including the mixed contact.
-- R can be a matrix algebra. k generates the infinitesimal gauge change.
theorem twoInsertions {R : Type} [Mul R] [Add R] [Sub R] [OfNat R 1]
    (assoc : ∀ x y z : R, x*y*z=x*(y*z))
    (dl : ∀ x y z : R, x*(y-z)=x*y-x*z)
    (dr : ∀ x y z : R, (x-y)*z=x*z-y*z)
    (l : ∀ x : R, 1*x=x) (r : ∀ x : R, x*1=x)
    (cancel : ∀ a b c d : R, (a-b)+(c-d)-(a-d)=c-b)
    (G H k J : R) (inv : H*G=1) (rinv : G*H=1) :
    (G*J)*(G*(H*k-k*H)*G) + (G*(H*k-k*H)*G)*(J*G)
      - G*(J*k-k*J)*G = k*(G*J*G)-(G*J*G)*k := by
  have strip : G*(H*k-k*H)*G = k*G-G*k := by
    rw [dl, dr, ←assoc G H, rinv, l, ←assoc G k, assoc (G*k), inv, r]
  rw [strip, dl, dr, dl G (J*k), dr]
  simp only [assoc]
  exact cancel _ _ _ _

-- Same stress divergence on each sheet, including transverse improvements.
theorem stress (s t h k a b : Int) (ward : a=k-h) (tr : b=0) :
    (s+t)*(a+b)-(t-s)*(k+h)=2*(s*k-t*h) := by
  rw [ward, tr, Int.add_zero, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.mul_add, Int.mul_add]
  omega

-- After clearing denominators, the repeat statistic has form B0+b*z+c*z²
-- on [-m,m] with b>2*c*m and c>0.
def curve (a b c z : Int) := a+b*z+c*(z*z)
theorem strict (a b c m x y : Int) (hc : 0 < c) (hb : 2*(c*m)<b)
    (hx : -m ≤ x) (hy : x < y) : curve a b c x < curve a b c y := by
  have h₁ := Int.mul_nonneg (Int.le_of_lt hc) (show 0 ≤ x+y+2*m by omega)
  rw [Int.mul_add, Int.mul_left_comm c 2 m] at h₁
  have h₂ := Int.mul_pos (show 0 < b+c*(x+y) by omega) (Int.sub_pos_of_lt hy)
  rw [Int.add_mul, Int.mul_sub, Int.mul_assoc, Int.add_mul, Int.mul_sub,
      Int.mul_sub, Int.mul_comm y x] at h₂
  have hx' : x*y-x*x+(y*y-x*y)=y*y-x*x := by omega
  rw [hx', Int.mul_sub c] at h₂
  unfold curve
  omega

-- For the two blocks with distinct axial levels, saturation annihilates
-- every cross-block contribution when the transition masses are nonnegative.
theorem saturate (d x y : Int) (hd : d ≠ 0) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (eq : d*d*(x+y)=0) : x=0 ∧ y=0 := by
  by_cases h : x+y=0
  · omega
  · exact False.elim ((Int.mul_ne_zero (Int.mul_ne_zero hd hd) h) eq)

#print axioms twoInsertions
#print axioms stress
#print axioms strict
#print axioms saturate
end Repeat

namespace Repeat

-- A finite collection of additional closed walks cannot erase the witness.
-- Coefficients may be rational after clearing denominators.
theorem closedWalks (seed : Int) (walks : List (Int × Int))
    (weights : ∀ p ∈ walks, 0 ≤ p.1) :
    seed ≤ seed + (walks.map (fun p => p.1 * ((p.2*p.2)*(p.2*p.2)))).sum := by
  induction walks with
  | nil => simp
  | cons p ps ih =>
    have hp := weights p (by simp)
    have hps := ih (by
      intro r hr
      exact weights r (List.mem_cons_of_mem p hr))
    have sq : 0 ≤ (p.2*p.2)*(p.2*p.2) := by
      by_cases h : 0 ≤ p.2*p.2
      · exact Int.mul_nonneg h h
      · have hn : 0 ≤ -(p.2*p.2) := by omega
        have hw := Int.mul_nonneg hn hn
        rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hw
        exact hw
    have hw := Int.mul_nonneg hp sq
    simp only [List.map_cons, List.sum_cons]
    omega

#print axioms closedWalks
end Repeat

namespace Repeat

-- After clearing denominators. The same contact term in two fourth
-- derivatives cancels and any positive total walk weight separates them.
theorem quarticSeparation (x y D C : Int) (lt : x < y) (w : 0 < D) :
    C - 4*(y*D) < C - 4*(x*D) := by
  have sep := Int.mul_pos (Int.sub_pos_of_lt lt) w
  rw [Int.sub_mul] at sep
  omega

#print axioms quarticSeparation
end Repeat
