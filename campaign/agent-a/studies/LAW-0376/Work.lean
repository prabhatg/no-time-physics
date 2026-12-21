import Mathlib
noncomputable section
namespace L376
open Finset

-- Signs of ports may be reversed before using this one-sided estimate.
theorem stability (s : Finset ℕ) (u v t e : ℕ → ℝ) (B : ℝ)
    (hu : ∑ i ∈ s, (u i)^2 = 1) (hv : ∑ i ∈ s, (v i)^2 = 1)
    (hb : 0 ≤ B)
    (he : ∀ i ∈ s, (e i)^2 ≤ B*(1-(t i)^2)) :
    (∑ i ∈ s, (u i*e i)*v i)^2 ≤
      2*B*(1-∑ i ∈ s, u i*v i*t i) := by
  have a := sum_mul_sq_le_sq_mul_sq s (fun i => u i*e i) v
  rw [hv, mul_one] at a
  apply a.trans
  have c : ∀ i ∈ s, (u i*e i)^2 ≤
      B*((u i)^2 + (v i)^2 - 2*(u i*v i*t i)) := by
    intro i hi
    nlinarith only [mul_le_mul_of_nonneg_left (he i hi) (sq_nonneg (u i)),
      mul_nonneg hb (sq_nonneg (v i-u i*t i))]
  have d := sum_le_sum c
  rw [←mul_sum,sum_sub_distrib,sum_add_distrib,←mul_sum,hu,hv] at d
  linarith

theorem support (s : Finset ℕ) (u v t : ℕ → ℝ)
    (hu : ∑ i ∈ s, (u i)^2 = 1) (hv : ∑ i ∈ s, (v i)^2 = 1)
    (ht : ∀ i ∈ s, (t i)^2 ≤ 1) :
    ∑ i ∈ s, u i*v i*t i ≤ 1 := by
  have h : ∀ i ∈ s, 2*(u i*v i*t i) ≤ (u i)^2 + (v i)^2 := by
    intro i hi
    nlinarith only [sq_nonneg (v i-u i*t i),
      mul_le_mul_of_nonneg_left (ht i hi) (sq_nonneg (u i))]
  have r := sum_le_sum h
  rw [←mul_sum,sum_add_distrib,hu,hv] at r
  linarith

def T (x : ℝ) := 4*((5-x)/4)^3-3*((5-x)/4)
def P (x : ℝ) := (x-1)*(x-3)*(x-7)*(x-9)
def D (a : ℝ) := (a+1)*(a+3)*(a+7)*(a+9)
theorem expandT (x : ℝ) :
    T x = 65/16 + (-63/16)*x+(15/16)*x^2+(-1/16)*x^3 := by unfold T; ring
theorem band (x : ℝ) (h : 1 ≤ x) (j : x ≤ 9) : (T x)^2 ≤ 1 := by
  have b : 1-(T x)^2=(x-1)*(9-x)*((x-3)*(x-7))^2/256 := by unfold T; ring
  exact sub_nonneg.mp (b.symm ▸ (show 0 ≤ (x-1)*(9-x)*((x-3)*(x-7))^2/256 from
    div_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr j))
      (sq_nonneg _)) (by norm_num)))
theorem extrema (x : ℝ) :
    (P x)^2=256*(x-1)*(9-x)*(1-(T x)^2) := by unfold T P; ring
theorem rationalMax (x a : ℝ) :
    (a+1)*(a+9)*(x-1)*(9-x) ≤ 16*(x+a)^2 := by
  nlinarith only [sq_nonneg ((a+5)*x-5*a-9)]
theorem remBound (x a : ℝ) (h : 1 ≤ x) (k : x ≤ 9) :
    (a+1)*(a+9)*(P x)^2 ≤ 4096*(x+a)^2*(1-(T x)^2) := by
  rw [extrema]
  nlinarith only [mul_le_mul_of_nonneg_right (rationalMax x a)
      (sub_nonneg.mpr (band x h k))]
theorem interp (x a : ℝ) :
    x*D a+a*P x = (x+a)*(189+(a^3+20*a^2+130*a)*x+
       (-a^2-20*a)*x^2+a*x^3) := by unfold D P; ring
theorem moment (s : Finset ℕ) (c x : ℕ → ℝ)
    (f g h j : ℝ)
    (h1 : ∑ i ∈ s, c i*x i=0)
    (h2 : ∑ i ∈ s, c i*(x i)^2=0)
    (h3 : ∑ i ∈ s, c i*(x i)^3=0) :
    (∑ i ∈ s, c i*(f+g*x i+h*(x i)^2+j*(x i)^3)) =
        f*∑ i ∈ s, c i := by
  simp_rw [show ∀ i, c i*(f+g*x i+h*(x i)^2+j*(x i)^3)=
    f*c i+g*(c i*x i)+h*(c i*(x i)^2)+j*(c i*(x i)^3) by intro i; ring]
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,←mul_sum,←mul_sum,
      ←mul_sum,←mul_sum,h1,h2,h3]
  ring
theorem spectral3 (s : Finset ℕ) (c x : ℕ → ℝ)
    (h1 : ∑ i ∈ s, c i*x i=0)
    (h2 : ∑ i ∈ s, c i*(x i)^2=0)
    (h3 : ∑ i ∈ s, c i*(x i)^3=0) :
    (∑ i ∈ s, c i*T (x i))=65/16 * ∑ i ∈ s, c i := by
  simp_rw [expandT]
  exact moment s c x _ _ _ _ h1 h2 h3
theorem exactShift (r y b : ℝ) (h : 65*r=16)
    (e : (y-189/640*r)^2 ≤ 2*b*(1-65/16*r)) :
    y=189/640*r := by
  rw [show 1-65/16*r=0 by linarith,mul_zero] at e
  nlinarith
theorem exactD : D 1=640 ∧ D 4=5005 := by norm_num [D]
theorem graphBound (x : ℝ) (h : 65/16*x ≤ 1) : x ≤ 16/65 := by linarith
theorem mode (x s : ℝ) (hx : 0<x) (hs : 0<s) :
    1/x * (x/(x+s))=1/(x+s) := by field_simp
theorem inverseEntry (a : ℝ) (h : D a ≠ 0) :
    (16/D a)/(16/189) = 189/D a := by field_simp; ring
theorem ladder (t : ℝ) :
    (t^2-8)^2-4*t^2=(t-4)*(t-2)*(t+2)*(t+4) := by ring
theorem bypass (x s : ℝ) : (x+s)^2-x^2=2*x*s+s^2 := by ring
theorem covGain (a b c p q : ℝ) :
    (p*q*c)^2*(a*b)=(p^2*a)*(q^2*b)*c^2 := by ring
theorem thermal (r t k : ℝ) (h : k ≠ 0) : (k*t)*(r/k)=t*r := by field_simp; ring
theorem relaxation (x a : ℝ) (h : 0<x) (k : 0<a) :
    x/(x+a)+a/(x+a)=1 := by rw [←add_div,div_self (by linarith)]
theorem work (a b c x y : ℝ) :
    a*x^2/2+b*y^2/2+c*x*y-(a*x^2/2+b*y^2/2)=c*x*y := by ring
theorem impostor (r : ℝ) : (r-1/3)-(r+1/3)= -2/3 := by ring
theorem inertia (r w : ℝ) : (r+w^2)-(r-w^2)=2*w^2 := by ring
theorem staticGap (r c : ℝ) : (r-c)-(r-c-1)=1 := by ring
theorem commutator (a b : ℝ) : (a+b)-(a-b)=2*b := by ring
theorem quad (a b : ℝ) : 4*a*b=(a+b)^2-(a-b)^2 := by ring
theorem fieldGain (k r n : ℝ) (h : k ≠ 0) : n/k^4*(k^4*r)=n*r := by field_simp; ring
theorem inverseClock (k t w : ℝ) (h : k ≠ 0) : w/k*(k*t)=w*t := by field_simp; ring
theorem separate (k t v : ℝ) : (k*t)*v=k*(t*v) := by ring
theorem stencil (z : ℝ) :
    2-(16*z-4*(2*z^2-1))/6=4*(1-z)^2/3 := by ring
theorem hidden (x p q : ℝ) : x*p-x*q=x*(p-q) := by ring
theorem hiddenVar (n : ℝ) : (2*n^2+n)-(n^2+n)=n^2 := by ring
theorem forceSlope (a b u v : ℝ) :
    (a*b+u*v)^2+(a*v-b*u)^2=(a^2+u^2)*(b^2+v^2) := by ring
end L376
#print axioms L376.stability
#print axioms L376.support
#print axioms L376.expandT
#print axioms L376.band
#print axioms L376.extrema
#print axioms L376.rationalMax
#print axioms L376.remBound
#print axioms L376.interp
#print axioms L376.moment
#print axioms L376.spectral3
#print axioms L376.exactShift
#print axioms L376.exactD
#print axioms L376.graphBound
#print axioms L376.mode
#print axioms L376.inverseEntry
#print axioms L376.ladder
#print axioms L376.bypass
#print axioms L376.covGain
#print axioms L376.thermal
#print axioms L376.relaxation
#print axioms L376.work
#print axioms L376.impostor
#print axioms L376.inertia
#print axioms L376.staticGap
#print axioms L376.commutator
#print axioms L376.quad
#print axioms L376.fieldGain
#print axioms L376.inverseClock
#print axioms L376.separate
#print axioms L376.stencil
#print axioms L376.hidden
#print axioms L376.hiddenVar
#print axioms L376.forceSlope
