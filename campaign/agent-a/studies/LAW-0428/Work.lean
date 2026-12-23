import Mathlib
namespace L428

theorem balance (x y : ℝ) (h : 1 + x - y = 1) : x = y := by linarith

theorem propagate (x : ℕ → ℝ) (h0 : x 0 = 1)
    (h : ∀ i, 1 + x i - x (i+1) = 1) (n : ℕ) : x n = 1 := by
  induction n with
  | zero => exact h0
  | succ n ih => exact (balance _ _ (h n)).symm.trans ih

theorem binaryDefect (x y : ℝ) (hx : x^2=x) (hy : y^2=y) :
    (1 + x - y - 1)^2 = x*(1-y)+y*(1-x) := by
  linear_combination hx + hy

theorem localCost (p x y : ℝ) (hp : 1 ≤ p) (he : p^2=p+1) :
    2*x*y ≤ (p-1)*x^2+p*y^2 := by
  have hz : (p-1)*x^2+p*y^2-2*x*y = (p-1)*(x-p*y)^2 := by
    linear_combination (2*x*y-p*y^2)*he
  apply sub_nonneg.mp
  rw [hz]
  exact mul_nonneg (sub_nonneg.mpr hp) (sq_nonneg (x-p*y))

-- States with one 1, and the three complements in corresponding order.
theorem triple (p x y z a b c : ℝ) (hp : 1 ≤ p) (he : p^2=p+1) :
    2*(x*b+x*c+y*a+y*c+z*a+z*b) ≤
    p*(x^2+2*y^2+z^2+a^2+2*b^2+c^2) := by
  linarith only [localCost p x b hp he, localCost p z b hp he,
    localCost p a y hp he, localCost p c y hp he, sq_nonneg (x-c), sq_nonneg (z-a)]

theorem tightTriple (p : ℝ) (he : p^2=p+1) :
    2*(4*(p-1)+2) = p*(4+4*(p-1)^2) := by
  linear_combination (4-4*p)*he

theorem tiltOne (t : ℝ) (h : 1 ≤ t) :
    3*(t^4-t^2) ≤ t^6-1 := by
  have h1 : 0 ≤ t-1 := by linarith
  have h2 : 0 ≤ t+1 := by linarith
  have h3 : 0 ≤ (t-1)^3*(t+1)^3 := by positivity
  linarith only [h3]

theorem tiltTwo (t : ℝ) (h : 1 ≤ t) :
    3*(t^5-t) ≤ 2*(t^6-1) := by
  have h1 : 0 ≤ t-1 := by linarith
  have h2 : 0 ≤ t := by linarith
  have h3 : 0 ≤ (t-1)^3*(t+1)*(2*t^2+t+2) := by positivity
  linarith only [h3]

theorem tiltThree (t : ℝ) : 3*(t^6-t^0) = 3*(t^6-1) := by ring

theorem contraction (drift loss c k w : ℝ) (hw : 0 ≤ w)
    (hc : c ≤ k) (hd : drift ≤ c*w) (hl : k*w ≤ loss) :
    drift-loss ≤ 0 := by linarith [mul_le_mul_of_nonneg_right hc hw]

theorem jointBound (prob moment weight : ℝ) (hw : 0 < weight)
    (h : prob*weight ≤ moment) (hm : moment ≤ 1) :
    prob ≤ 1/weight := (le_div_iff₀ hw).mpr (h.trans hm)

theorem jointSlack (p w c : ℝ) (hw : 0 < w)
    (h : p*w ≤ 1+c) : p ≤ (1+c)/w := (le_div_iff₀ hw).mpr h

theorem exposure (a n p g d : ℝ) (h : 0 < 2*p*g) (lo : n ≤ a)
    (hi : a ≤ 2*p*g*d) : n/(2*p*g) ≤ d := by
  apply (div_le_iff₀ h).mpr
  rw [mul_comm d]
  exact lo.trans hi

theorem clockDefect (x y : ℝ) (hx : x^2=x) (hy : y^2=y) :
    (1+x-y)^2 - 1 = 2*(x-y) + x*(1-y)+y*(1-x) := by
  linear_combination hx + hy

end L428
#print axioms L428.balance
#print axioms L428.propagate
#print axioms L428.binaryDefect
#print axioms L428.localCost
#print axioms L428.triple
#print axioms L428.tightTriple
#print axioms L428.tiltOne
#print axioms L428.tiltTwo
#print axioms L428.tiltThree
#print axioms L428.contraction
#print axioms L428.jointBound
#print axioms L428.jointSlack
#print axioms L428.exposure
#print axioms L428.clockDefect
