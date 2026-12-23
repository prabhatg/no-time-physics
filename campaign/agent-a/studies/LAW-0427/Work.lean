import Mathlib
namespace L427

-- Any number of matched segments, including a history-dependent branch
-- once its classical outcomes have been fixed.
theorem segments {R : Type*} [Monoid R] (v : R)
    (xs : List (R × R)) (h : ∀ p ∈ xs, p.1 * v = v * p.2) :
    (xs.map Prod.fst).prod * v = v * (xs.map Prod.snd).prod := by
  induction xs with
  | nil => simp
  | cons p ps ih =>
    have e := h p (by simp)
    have f := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.prod_cons]
    rw [mul_assoc, f, ← mul_assoc, e, mul_assoc]

theorem endpoints {R : Type*} [Monoid R] (x y v a b : R)
    (h : x * v = v * y) (ha : v * a = a) (hb : b * v = b) :
    b * x * a = b * y * a := by
  calc
    _ = b * (x * (v * a)) := by rw [ha, mul_assoc]
    _ = b * v * y * a := by rw [← mul_assoc x, h] <;> simp only [mul_assoc]
    _ = _ := by rw [hb]

-- The inclusion-exclusion isolates the ordered two-kick path.
theorem mixed {R : Type*} [Ring R] (x y z a b : R) :
    x*(1+a)*y*(1+b)*z - x*(1+a)*y*z - x*y*(1+b)*z + x*y*z =
    x*a*y*b*z := by noncomm_ring

-- Eliminate the monitored variables in a block row. Use corner blocks
-- in a common ring, assuming the displayed cancellation identities.
theorem eliminate {R : Type*} [Ring R] (a b g c d k : R)
    (h : a*g + b*c = 1) (hb : a*d*k = -b) :
    a*(g-d*k*c) = 1 := by
  rw [mul_sub, ← mul_assoc a, ← mul_assoc a, hb, neg_mul, sub_neg_eq_add, h]

-- Remove both diagonal factors around the inverse response.
theorem scaleCancel {R : Type*} [Monoid R] (x y l r u v k : R)
    (hr : r*v = 1) (hl : u*l = 1) :
    (x*r)*(v*k*u)*(l*y) = x*k*y := by
  calc
    _ = x*(r*v)*k*(u*l)*y := by simp only [mul_assoc]
    _ = _ := by simp [hr, hl]

theorem inverseProduct {R : Type*} [Monoid R] (l m r v k u : R)
    (hr : r*v = 1) (hm : m*k = 1) (hl : l*u = 1) :
    (l*m*r)*(v*k*u) = 1 := by
  calc
    _ = l*m*(r*v)*k*u := by simp only [mul_assoc]
    _ = _ := by simp only [hr, mul_one, mul_assoc l m k, hm, hl]

theorem determinant (a b c d x y z w : ℝ) :
    (x*a*z)*(y*d*w)-(x*b*w)*(y*c*z) = x*y*z*w*(a*d-b*c) := by ring

theorem deletion (s : ℝ) : (1+s)/2 = 0 ↔ s = -1 := by constructor <;> intro h <;> linarith

theorem thirdMoment (s g : ℝ) :
    g*((1+s)/2)*g = (1+s)*g^2/2 := by ring

theorem occupation (x : ℝ) :
    3*x*(1-x)^2/2 + 3*x^2*(1-x)/2 ≤ 3/8 := by
  nlinarith [sq_nonneg (2*x-1)]

theorem interference (a b : ℝ) : (a+b)^2-(a-b)^2 = 4*a*b := by ring

theorem perturb (a b e : ℝ) (h : |a-b| ≤ e) (h1 : |a| ≤ 1) (h2 : |b| ≤ 1) :
    |a^2-b^2| ≤ 2*e := by
  rw [sq_sub_sq, abs_mul, mul_comm 2, mul_comm |a+b|]
  exact mul_le_mul h (by linarith [abs_add_le a b]) (abs_nonneg _) (le_trans (abs_nonneg _) h)

end L427
#print axioms L427.segments
#print axioms L427.endpoints
#print axioms L427.mixed
#print axioms L427.eliminate
#print axioms L427.scaleCancel
#print axioms L427.inverseProduct
#print axioms L427.determinant
#print axioms L427.deletion
#print axioms L427.thirdMoment
#print axioms L427.occupation
#print axioms L427.interference
#print axioms L427.perturb
