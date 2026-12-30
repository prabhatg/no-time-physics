import Mathlib
namespace L495
variable (a b c d e f g h i j k l m n p q r s t u v w x y z : ℝ)

theorem nullPair : ((a+b)/2)^2 - ((a-b)/2)^2 = a*b := by ring
theorem detCone : (t+z)*(t-z) - (x*x+y*y) = t^2-(x^2+y^2+z^2) := by ring
theorem reciprocal (hp : p ≠ 0) : (a*p)*(b/p)=a*b := by field_simp; ring
theorem excess (hb : b > 0) (ha : a > 0) :
    a/b+b/a-2=(a-b)^2/(a*b) := by field_simp; ring
theorem update (h : a+b=1) : a*x+b*x=x := by rw [← add_mul,h,one_mul]
theorem future (h : a+b=1) (ha : 0 ≤ a) (hb : 0 ≤ b) (hx : 1 ≤ x) (hy : 1 ≤ y) :
    1 ≤ a*x+b*y := by nlinarith [mul_nonneg ha (sub_nonneg.mpr hx),mul_nonneg hb (sub_nonneg.mpr hy)]
theorem compose : b*(a*x+(1-a)*u)+(1-b)*u=b*a*x+(1-b*a)*u := by ring
theorem massShell (h : a^2-b^2=1) : (m*c*a)^2-(m*c*b)^2=(m*c)^2 := by
  calc
    _ = (m*c)^2*(a^2-b^2) := by ring
    _ = _ := by rw [h,mul_one]
theorem orthogonal (h : g^2-x^2-y^2-z^2=1) :
    r*g*g-r*x*x-r*y*y-r*z*z-r=0 := by linear_combination r*h
theorem fluxUnique (h : 1-r+f=0) : f=r-1 := by linarith
theorem cost (h : 1 ≤ r) (hm : 0 ≤ m) (ht : 0 < t) :
    0 ≤ m*(r-1)/t := by exact div_nonneg (mul_nonneg hm (sub_nonneg.mpr h)) ht.le
theorem clockBudget (h : t ≠ 0) : t*(m*(r-1)/t)=m*(r-1) := by field_simp
theorem pulse (h : a+b=1) : (g-1)*a + (g-1)*b=g-1 := by rw [← mul_add,h,mul_one]
theorem lap (h : g^2=1+b) : g^2-b*c-1=b*(1-c) := by rw [h]; ring
theorem pole (h : 1+z^2 ≠ 0) :
    1-1/(1+z^2)=z^2/(1+z^2) := by field_simp
theorem response (h : 1+z^2 ≠ 0) :
    (1/(1+z^2))^2+(z/(1+z^2))^2=1/(1+z^2) := by field_simp; ring
theorem forceTime (h : g^2=1+b) : g^2*(1-c)-b*(1-c)=1-c := by rw [h]; ring
theorem torque (h : 1-b^2=d) : p-p*b^2=p*d := by rw [← h]; ring
theorem gapIdentity (h : g^2-b^2=1) :
    g^2*(1-c)-(g^2-b^2*c-1)=1-c := by linear_combination -c*h
theorem noWarmFree (h : m > 0) (ht : t>0) (h₁ : m*(r-1)/t=0) :
    r=1 := by
  have a := (div_eq_zero_iff.mp h₁).resolve_right ht.ne'
  have b := (mul_eq_zero.mp a).resolve_left h.ne'
  linarith
theorem historyPair : (1-a)*x^2+a*y^2-((1-a)*x+a*y)^2 = a*(1-a)*(x-y)^2 := by ring
theorem derivativeSplit : (1-k)*(a-b)+k*(a-b)=a-b := by ring
theorem pulseIntegral : (1-a)*(1-b)+(1-a)*b=1-a := by ring
theorem phaseRatio (hm : m ≠ 0) (hh : h ≠ 0) :
    m/h*(h/m)*e/m=e/m := by field_simp
theorem branchSwap : (a-b)^2=(b-a)^2 := by ring
theorem lagMoment : (x-y)^2+2*x*y=x^2+y^2 := by ring
theorem radar (h : c ≠ 0) : c*((2*d/c)+t)/2=d+c*t/2 := by field_simp; ring
theorem energyRatio (ha : a ≠ 0) : (1/(2*a/3))=3/(2*a) := by field_simp
theorem sumRule (h : a+b=1) : 2*(g-1)*a + 2*(g-1)*b=2*(g-1) := by
  rw [← mul_add,h,mul_one]
theorem unitBound (h : a^2+b^2 ≤ 1) : b^2 ≤ 2*(1-a) := by nlinarith [sq_nonneg (1-a)]
theorem twoScale (h : a+b=1) :
    a*t^2+b*s^2-(a*t+b*s)^2=a*b*(t-s)^2 := by
  rw [show b=1-a by linarith]; ring

theorem delayedCenter (h : t*y=u-v) : c*u-c*t*y=c*v := by linear_combination -c*h
theorem centerClock (h : t*d=2*(r-y)) : r=y+t*d/2 := by linarith
theorem centerOrbit : (x-t*p)*q-(y-t*q)*p=x*q-y*p := by ring
theorem torqueRepair : (x-t*p)*b-(y-t*q)*a-(x*b-y*a)=t*(q*a-p*b) := by ring
theorem cutBand (h : l ≤ p) (k : l ≤ q) (hl : 0 ≤ l) (h₁ : 0 ≤ d) :
    l^2*d ≤ p*q*d := by
  apply mul_le_mul_of_nonneg_right _ h₁
  rw [sq]
  exact mul_le_mul h k hl (le_trans hl h)
theorem kernelFloor (h : x ≤ y) (hx : 0 ≤ x) :
    x*(1+y) ≤ y*(1+x) := by nlinarith
end L495
#print axioms L495.nullPair
#print axioms L495.detCone
#print axioms L495.reciprocal
#print axioms L495.excess
#print axioms L495.update
#print axioms L495.future
#print axioms L495.compose
#print axioms L495.massShell
#print axioms L495.orthogonal
#print axioms L495.fluxUnique
#print axioms L495.cost
#print axioms L495.clockBudget
#print axioms L495.pulse
#print axioms L495.lap
#print axioms L495.pole
#print axioms L495.response
#print axioms L495.forceTime
#print axioms L495.torque
#print axioms L495.gapIdentity
#print axioms L495.noWarmFree
#print axioms L495.historyPair
#print axioms L495.derivativeSplit
#print axioms L495.pulseIntegral
#print axioms L495.phaseRatio
#print axioms L495.branchSwap
#print axioms L495.lagMoment
#print axioms L495.radar
#print axioms L495.energyRatio
#print axioms L495.sumRule
#print axioms L495.unitBound
#print axioms L495.twoScale
#print axioms L495.delayedCenter
#print axioms L495.centerClock
#print axioms L495.centerOrbit
#print axioms L495.torqueRepair
#print axioms L495.cutBand
#print axioms L495.kernelFloor
