import Mathlib

namespace L449

theorem virial (k v p b : ℝ) (bal : 2*k+p*v=0) (defB : b= -(k+v)) :
    (2-p)*k=p*b := by linear_combination bal - p*defB

theorem mean (t r q d : ℝ) (h : d=1-r*q) :
    d*t+q*(r*t)=t := by rw [h]; ring

theorem variance (t r q n2 : ℝ) (h : n2=(r*t)^2+r*t) :
    q^2*(n2-(r*t)^2)=q^2*r*t := by rw [h]; ring

theorem generator (r x w : ℝ) :
    r*(Real.cos x-1) = -(2*r*Real.sin (x/2)^2) ∧
    w-r*x+r*Real.sin x=w+r*(Real.sin x-x) := by
  constructor
  · have h := Real.cos_two_mul' (x/2)
    rw [show 2*(x/2)=x by ring] at h
    rw [h]
    linear_combination r * Real.sin_sq_add_cos_sq (x/2)
  · ring

theorem modulus (x y : ℝ) :
    Complex.normSq (Complex.exp ⟨x,y⟩) = (Real.exp x)^2 := by
  rw [Complex.normSq_eq_norm_sq, Complex.norm_exp]

theorem positive (r x : ℝ) (h : 0 ≤ r) :
    0 ≤ 2*r*Real.sin (x/2)^2 := by positivity

theorem smallGap (r x : ℝ) (h : 0 ≤ r) :
    2*r*Real.sin (x/2)^2 ≤ r*x^2/2 := by
  have H : |Real.sin (x/2)| ≤ |x/2| := Real.abs_sin_le_abs
  have Q : Real.sin (x/2)^2 ≤ (x/2)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) H 2
  nlinarith [mul_le_mul_of_nonneg_left Q h]

theorem diagonalEnergy (r d e p : ℝ) :
    e*(r*(p-p)+d*(e*p-p*e))=0 := by ring

theorem pairRate (r c u : ℝ) :
    2*(r-c)*(1-u)+c*(1-1)=2*r*(1-u)-2*c*(1-u) := by ring

theorem cluster (a b : ℝ) (unit : a^2+b^2=1) :
    (1-a)^2+b^2=2*(1-a) := by nlinarith

theorem clusterLoss (x : ℝ) (pos : 0 ≤ x) (h : x*x=1) :
    x=1 := by nlinarith

theorem work (g v : ℝ) (hg : 0 < g) (hv : v < 0) :
    0 < -2*g*v := by nlinarith

theorem traceCost (r s a b : ℝ) (hr : 0 < r) (hs : 0 < s)
    (h : r*a^2+s*b^2=0) : a=0 ∧ b=0 := by
  have i : 0 ≤ r*a^2 := by positivity
  have j : 0 ≤ s*b^2 := by positivity
  have k : r*a^2=0 := by linarith
  have l : s*b^2=0 := by linarith
  constructor
  · exact pow_eq_zero (Or.resolve_left (mul_eq_zero.mp k) hr.ne')
  · exact pow_eq_zero (Or.resolve_left (mul_eq_zero.mp l) hs.ne')

theorem echo (a b : ℝ) (ha : a^2=2) (hb : b=1-a) :
    b^2=3-2*a := by rw [hb]; nlinarith

theorem margin (s d : ℝ) (h : 4/5 ≤ s) (i : s ≤ 1) (j : |d| ≤ 1/20) :
    s*(37/100)+d ≤ 42/100 ∧ s*(84/100)+d ≥ 622/1000 := by
  obtain ⟨p,q⟩ := abs_le.mp j
  constructor <;> linarith

end L449

#print axioms L449.virial
#print axioms L449.mean
#print axioms L449.variance
#print axioms L449.generator
#print axioms L449.modulus
#print axioms L449.positive
#print axioms L449.smallGap
#print axioms L449.diagonalEnergy
#print axioms L449.pairRate
#print axioms L449.cluster
#print axioms L449.clusterLoss
#print axioms L449.work
#print axioms L449.traceCost
#print axioms L449.echo
#print axioms L449.margin
