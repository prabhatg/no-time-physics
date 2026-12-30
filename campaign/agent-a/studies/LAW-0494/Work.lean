import Mathlib
namespace L494
variable (a b c d e f g h k m n p q r s t u v w x y z : ℝ)

theorem linkRate (hn : 0 < n) :
    n / (n / q) = q := by field_simp
theorem rulerMismatch (h : 0 < q) :
    n/q - 1 = (n-q)/q := by field_simp
theorem localSpeed (hn : 0 < n) (hq : 0 < q) :
    (n/q)*q/n=1 := by field_simp
theorem relaySlope : (2-f)-1 = 1-f := by ring
theorem ppnCone (h : 0 ≤ f) (h' : f ≤ 1) :
    0 ≤ 1-f ∧ 1-f ≤ 1 := by constructor <;> linarith
theorem restForce : -(m*c^2)*(-x) = m*(c^2*x) := by ring
theorem gap (h₁ : x = n - q) (h₂ : y = n - q) : x+y=2*(n-q) := by linarith
theorem realGain (h₁ : p=n-q) (h₂ : r=m-q) :
    1-p-r+p*x+r*x=1-(n+m-2*q)*(1-x) := by rw [h₁,h₂]; ring
theorem complexLoss (h : c^2+s^2=1) :
    1-((1-(p+q)*(1-c))^2+((p-q)*s)^2) =
    2*(1-c)*(p+q-(p-q)^2-2*(1-c)*p*q) := by
  linear_combination -(p-q)^2*h
theorem equalGain : 1-2*(n-q)*(1-c)=1-2*(1-c)*(n-q) := by ring
theorem triangle (h : x+y ≤ n+q) : n-q ≤ (n-x)+(n-y) := by linarith
theorem oneNoisy (h : x+y ≤ n+q) : n-q ≤ 2*(n-x) ∨ n-q ≤ 2*(n-y) := by
  by_cases h' : x ≤ y
  · left; linarith
  · right; linarith
theorem smoothDistant (h : x+y ≤ n+q) (h' : x-y ≤ e) :
    (n-q)-e ≤ 2*(n-x) := by linarith
theorem population (h : 0 ≤ s) (h₁ : v ≤ w) (h₂ : s*w ≤ t) : s*v ≤ t :=
  le_trans (mul_le_mul_of_nonneg_left h₁ h) h₂
theorem recordMean (h : a+b=1) : a*x+b*x=x := by
  rw [← add_mul,h,one_mul]
theorem echo (h : x^2+y^2=2*v) :
    (x+y)^2 = 2*v+2*x*y ∧ (x-y)^2 = 2*v-2*x*y := by
  constructor <;> nlinarith
theorem echoSum : (x+y)^2+(x-y)^2=2*(x^2+y^2) := by ring
theorem dispersion : (m*c^2*n)^2 + (q*c*p)^2 =
    c^2*(m^2*c^2*n^2+q^2*p^2) := by ring
theorem covariance (h₁ : a+b=n) (h₂ : a+c=m) :
    (a+b)*(a+c)-a=n*m-a := by rw [h₁,h₂]
theorem counterBound (h₁ : |x| ≤ 1) (h₂ : |y| ≤ 1) : |x-y| ≤ 2 :=
  le_trans (abs_sub x y) (by linarith)
theorem finiteMemory (h₁ : -m*r^2 ≤ x) :
    r*(1-r)+2*x ≥ r*(1-(2*m+1)*r) := by linarith
theorem twoLayerFloor :
    r*(1-r)-r^2=r*(1-2*r) := by ring
theorem fieldPair : m*(k*n) = n*(k*m) := by ring
theorem boundOverlap (h₁ : a+b ≤ 1+f) (h₂ : a=b) :
    2*a ≤ 1+f := by linarith
theorem rateRatio (h : 0 < x) (h' : c*x ≤ d) : c ≤ d/x :=
  (le_div_iff₀ h).mpr h'
theorem siteChannel : (1-n+n*c)^2+(n*s)^2 =
    1-2*n*(1-n)*(1-c)+n^2*(c^2+s^2-1) := by ring
theorem jointCompletion (h : 0 < x) :
    1+(1-x)/x=1/x := by field_simp
theorem rulerLoss (hq : 0 < q) :
    (1-(1-2*(n-q)*(1-c)))*(n/q) = 2*n*(n/q-1)*(1-c) := by
  field_simp
  ring
theorem shortTriangle (h : x+y ≤ n+q) (h₁ : n-x ≤ b) (h₂ : n-y ≤ b) :
    n-q ≤ 2*b := by linarith
theorem darkLink (hn : 0 < n) (h : q=n) :
    n/q=1 := by rw [h, div_self (ne_of_gt hn)]
theorem rateScale (h : n>0) (k : q>0) :
    (n/q)*(q^2/n) = q := by field_simp; ring
end L494
#print axioms L494.linkRate
#print axioms L494.rulerMismatch
#print axioms L494.localSpeed
#print axioms L494.relaySlope
#print axioms L494.ppnCone
#print axioms L494.restForce
#print axioms L494.gap
#print axioms L494.realGain
#print axioms L494.complexLoss
#print axioms L494.equalGain
#print axioms L494.triangle
#print axioms L494.oneNoisy
#print axioms L494.smoothDistant
#print axioms L494.population
#print axioms L494.recordMean
#print axioms L494.echo
#print axioms L494.echoSum
#print axioms L494.dispersion
#print axioms L494.covariance
#print axioms L494.counterBound
#print axioms L494.finiteMemory
#print axioms L494.twoLayerFloor
#print axioms L494.fieldPair
#print axioms L494.boundOverlap
#print axioms L494.rateRatio
#print axioms L494.siteChannel
#print axioms L494.jointCompletion
#print axioms L494.rulerLoss
#print axioms L494.shortTriangle
#print axioms L494.darkLink
#print axioms L494.rateScale
