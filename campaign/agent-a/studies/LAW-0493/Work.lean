import Mathlib

namespace L493
variable (a b c d e f g h j k l m n p q r s t u v w x y z : ℝ)

theorem conserve (h₁ : a+b=1) : 2*(a+b)-2=0 := by linarith
theorem advance (h₁ : a+b=1) : (2*a-1)+(2*b-1)=0 := by linarith
theorem spacing (h₁ : 0 ≤ x) (h₂ : x ≤ 1) (h₃ : 0 ≤ y) (h₄ : y ≤ 1) :
    1 ≤ 2+y-x ∧ 2+y-x ≤ 3 := by constructor <;> linarith
theorem noTwoLong (h₁ : 0 ≤ x) (h₂ : z ≤ 1)
    (h₃ : 2+y-x=3) (h₄ : 2+z-y=3) : False := by linarith
theorem pairCovariance :
    ((0:ℝ)*0+0*1+1*(-1)+1*0+(-1)*0+(-1)*1+0*(-1)+0*0)/8 = -1/4 := by norm_num
theorem gapVariance : ((-1:ℝ)^2+2*0^2+1^2)/4=1/2 := by norm_num
theorem telescope (F : ℕ → ℝ) (N : ℕ) :
    ∑ i ∈ Finset.range N, (F (i+1) - F i) = F N - F 0 := by
  induction N with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; ring
theorem bound (h₁ : 2*m-n = x-y) (h₂ : a ≤ x) (h₃ : x ≤ b)
    (h₄ : a ≤ y) (h₅ : y ≤ b) : |2*m-n| ≤ b-a := by
  rw [abs_le]; constructor <;> linarith
theorem closedCycle (h₁ : 2*m-n=x-x) : n=2*m := by linarith
theorem twoChoices (h₁ : x+y=1) : x*y ≤ (1:ℝ)/4 := by
  nlinarith [sq_nonneg (x-y)]
theorem driftEscape (h₁ : a+b=1) (h₂ : p+q=1) :
    (a*p+a*q)+(b*p+b*q)=1 := by
  calc
    _ = (a+b)*(p+q) := by ring
    _ = _ := by rw [h₁,h₂]; norm_num
theorem parityMix (h₁ : x^2+y^2=1) :
    ((1+(x^2-y^2))/2 = x*x) ∧ ((2*x*y)/2 = x*y) := by
  constructor <;> nlinarith
theorem positiveWeights (h₁ : -1 ≤ x) (h₂ : x ≤ 1) :
    0 ≤ (1+x)/2 ∧ 0 ≤ (1-x)/2 ∧ (1+x)/2+(1-x)/2=1 := by
  constructor
  · linarith
  constructor <;> linarith
theorem mixtureCap (h₁ : a ≤ c) (h₂ : b ≤ c)
    (h₃ : 0 ≤ p) (h₄ : p ≤ 1) : p*a+(1-p)*b ≤ c := by
  nlinarith [mul_nonneg h₃ (sub_nonneg.mpr h₁),
    mul_nonneg (sub_nonneg.mpr h₄) (sub_nonneg.mpr h₂)]
theorem rateDisk (h₁ : x^2+y^2=1) :
    (a*(1-x))^2+(a*y)^2=2*a*(a*(1-x)) := by
  linear_combination a^2*h₁
theorem weakReal (h₁ : a-b*p^2=x) (h₂ : b+a*p^2=y) :
    a*(1+p^4)=x+p^2*y := by
  rw [← h₁, ← h₂]; ring
theorem weakImag (h₁ : a-b*p^2=x) (h₂ : b+a*p^2=y) :
    b*(1+p^4)=y-p^2*x := by
  rw [← h₁, ← h₂]; ring
theorem weakNorm (h₁ : a-b*p^2=x) (h₂ : b+a*p^2=y) :
    (a^2+b^2)*(1+p^4)=x^2+y^2 := by
  rw [← h₁, ← h₂]; ring
theorem blockError (h₁ : 0 ≤ w) (h₂ : |x| ≤ 1) : |w*x| ≤ w := by
  rw [abs_mul, abs_of_nonneg h₁]; nlinarith
theorem ratioBound (h₁ : 0 ≤ a-e) (h₂ : a-e ≤ x)
    (h₃ : y ≤ b+e) (h₄ : 0 ≤ y) : (a-e)*y ≤ x*(b+e) := by
  exact mul_le_mul h₂ h₃ h₄ (le_trans h₁ h₂)
theorem twoBudget (h₁ : 0 < n)
    (h₃ : n*m=1) : m = 1/n := by
  apply (eq_div_iff (ne_of_gt h₁)).2
  rw [mul_comm, h₃]
theorem sharedVariance :
    p*(1-p)+(1-p)*(2-p) = 2*(1-p) := by ring
theorem sharedGain :
    (1-p+p*x)^2+(p*y)^2 - (1-2*p*(1-p)*(1-x)) =
      p^2*(x^2+y^2-1) := by ring
theorem sharedDenom :
    (1+(1-p)*(1-x))^2+((1-p)*y)^2 - (1+2*(1-p)*(2-p)*(1-x)) =
      (1-p)^2*(x^2+y^2-1) := by ring
theorem twoGaps : (2+y-x)+(2+z-y)=4+z-x := by ring
theorem repeated (h₁ : x=z) : (2+y-x)+(2+z-y)=4 := by linarith
theorem independentFloor :
    (1-p)^2 + p^2 ≥ 1/2 := by nlinarith [sq_nonneg (2*p-1)]
end L493
#print axioms L493.conserve
#print axioms L493.advance
#print axioms L493.spacing
#print axioms L493.noTwoLong
#print axioms L493.pairCovariance
#print axioms L493.gapVariance
#print axioms L493.telescope
#print axioms L493.bound
#print axioms L493.closedCycle
#print axioms L493.twoChoices
#print axioms L493.driftEscape
#print axioms L493.parityMix
#print axioms L493.positiveWeights
#print axioms L493.mixtureCap
#print axioms L493.rateDisk
#print axioms L493.weakReal
#print axioms L493.weakImag
#print axioms L493.weakNorm
#print axioms L493.blockError
#print axioms L493.ratioBound
#print axioms L493.twoBudget
#print axioms L493.sharedVariance
#print axioms L493.sharedGain
#print axioms L493.sharedDenom
#print axioms L493.twoGaps
#print axioms L493.repeated
#print axioms L493.independentFloor
