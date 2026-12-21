import Mathlib
noncomputable section
namespace L371

-- Linear functionals of interval weight. k is the pooling moment.
def curlGap (w : ℝ) := (1+18*w+5*w^2)/15
def lapse (w k : ℝ) := (1-w^2+k*(w^2+3*w))/6
theorem momentIdentity (w k : ℝ) :
    lapse w k = 5/2*curlGap w + (k-6)*(w^2+3*w)/6 := by
  unfold lapse curlGap
  ring

theorem integrated (s : Finset ℕ) (w u : ℕ → ℝ) (k : ℝ) :
    ∑ i ∈ s, u i * lapse (w i) k =
    5/2*(∑ i ∈ s, u i * curlGap (w i)) +
    (k-6)*(∑ i ∈ s, u i * ((w i)^2+3*w i)/6) := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [momentIdentity]
  ring

theorem uniqueWindow (x y j l : ℝ) (h : x ≠ y)
    (hj : (1-j)*x+j*y=0) (hl : (1-l)*x+l*y=0) : j=l := by
  have z : (j-l)*(x-y)=0 := by linear_combination hl - hj
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr h))

theorem signTest (k p : ℝ) (hp : 0 < p) :
    0 < (k-6)*p ↔ 6 < k := by
  constructor
  · intro h
    by_contra! hk
    exact (not_lt.mpr (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hk) hp.le)) h
  · intro h
    exact mul_pos (sub_pos.mpr h) hp

theorem uniformScaling (a v : ℝ) : (4*a*v-4*(a*v))=0 := by ring

theorem normalized (f c : ℝ) :
    (2*f)^2-f*c=f^2-f*(c-3*f) := by ring

-- After eliminating the shift and lapse. C=2/alpha, B=1/(1-beta).
-- d=Q*z/L, t=z/L, q=B*M. u is an independent lapse source.
theorem sourceSplit (C B r s u d q : ℝ) (hq : q = B*(C-1)-d) :
    s+C*(r+u)-d*r = s+(C-B*(C-1))*r+C*u+q*r := by
  rw [hq]
  ring

theorem poleSplit (p M B r : ℝ) :
    (p+M*B*r)^2 = p^2 + M*(2*B*r*p+M*B^2*r^2) := by ring

theorem mixedResidual (C B r s u M z t : ℝ)
    (hm : M*B^2=B^2*(C-1)-2*t-3*z*B) :
    -C*(r+u)^2 + 2*t*r^2 +
      2*B*r*(s+(C-B*(C-1))*r+C*u) + M*B^2*r^2
      - (2*B*s*r+(B^2-3*z*B)*r^2) =
      -C*((B-1)*r-u)^2 := by
  rw [hm]
  ring

theorem silent (C B r u : ℝ) (hc : 0<C) :
    -C*((B-1)*r-u)^2=0 ↔ (B-1)*r=u := by
  simp [ne_of_gt hc, sub_eq_zero]

theorem metricOnly (B : ℝ) (h : ∀ r : ℝ, (B-1)*r=0) : B=1 := by
  simpa [sub_eq_zero] using h 1

theorem rankOne (x y s t : ℝ) :
    x^2*s^2+2*x*y*s*t+y^2*t^2=(x*s+y*t)^2 := by ring

theorem ppnBlind (a b : ℝ) (h : a=2*b) : -4*(a-2*b)=0 := by rw [h]; ring

theorem coneEquation (a l : ℝ) :
    (2-a)*l=a*(2+3*l) ↔ (1-2*a)*l=a := by
  constructor <;> intro h <;> linarith

theorem cosmicRatio (a l : ℝ) (h : (1-2*a)*l=a) :
    (1-2*a)*(2+3*l)=2-a := by linear_combination 3*h

theorem speedVariance (p x y : ℝ) :
    p*x^2+(1-p)*y^2-(p*x+(1-p)*y)^2=p*(1-p)*(x-y)^2 := by ring

theorem ratioBoost (u a : ℝ) :
    (1-a/2)*(1-u)^2+a/2*(1+u)^2 = (1-u)^2+2*a*u := by ring

theorem signedGate (X Y a b C : ℝ) :
    Y-X-((C+a)+(C-b))/2=(Y-X-C)-(a-b)/2 := by ring

theorem balancedRead (e h r : ℝ) : (e-h-r)+r+h=e := by ring
theorem missingBinding (e b : ℝ) (h : 0<b) : e-b<e := by linarith
theorem heat (m x y : ℝ) (h : m>0) (h2 : m*x=m*y) : x=y :=
  mul_left_cancel₀ (ne_of_gt h) h2

-- Two independent scalar emissions proportional to mass plus stress.
theorem polarization (a b c d : ℝ) :
    ((a+c)+(b+d))^2-(a+c)^2-(b+d)^2=2*(a+c)*(b+d) := by ring
end L371
#print axioms L371.momentIdentity
#print axioms L371.integrated
#print axioms L371.uniqueWindow
#print axioms L371.signTest
#print axioms L371.uniformScaling
#print axioms L371.normalized
#print axioms L371.sourceSplit
#print axioms L371.poleSplit
#print axioms L371.mixedResidual
#print axioms L371.silent
#print axioms L371.metricOnly
#print axioms L371.rankOne
#print axioms L371.ppnBlind
#print axioms L371.coneEquation
#print axioms L371.cosmicRatio
#print axioms L371.speedVariance
#print axioms L371.ratioBoost
#print axioms L371.signedGate
#print axioms L371.balancedRead
#print axioms L371.missingBinding
#print axioms L371.heat
#print axioms L371.polarization
