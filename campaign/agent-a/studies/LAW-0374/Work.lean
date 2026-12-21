import Mathlib
noncomputable section
namespace L374
open Finset

theorem volumeGauge (k r v : ℝ) (h : k ≠ 0) :
    r/k^4*(k^4*v)=r*v := by field_simp <;> ring
theorem phaseGauge (m k t : ℝ) (h : k ≠ 0) :
    m/k*(k*t)=m*t := by field_simp <;> ring
theorem threshold (x y : ℝ) (h : 9*y=7*x+2) :
    1-y=7/9*(1-x) := by linarith
theorem trueCompensator (x : ℝ) (h : 9*x=7+2) : x=1 := by linarith
theorem blind (a b q : ℝ) (h : a ≠ b) (p : a*q=b*q) : q=0 := by
  have e : (a-b)*q=0 := by rw [sub_mul,p,sub_self]
  exact (mul_eq_zero.mp e).resolve_left (sub_ne_zero.mpr h)
theorem scaleWeights (q : ℝ) : 2/9+(1-2/9)*q=(2+7*q)/9 := by ring
theorem forceClock (x q r t s : ℝ) :
    (2*x*q*s)*(r-t) = (2*x*q*(r-t))*s := by ring
theorem upperD (x A B e : ℝ) (h : 0<A-e*B) (g : 0<1+B*x) :
    A*x/(1+B*x) ≤ e ↔ x ≤ e/(A-e*B) := by
  rw [div_le_iff₀ g,le_div_iff₀ h]
  constructor <;> intro w <;> linarith
theorem chargeNull (w x y : ℝ) :
    (x+w*y)-(x+w*y)=0 := by ring
theorem ward (j q : ℝ) : -j*q+j*q=0 := by ring
theorem vacuum (a b l : ℝ) :
    (16*b+16*a*(3/2-l)-16*a)-4*(4*b+4*a*(3/2-l)-2*a) = -8*a := by ring
theorem cubic (a b c r : ℝ) :
    (64*b+c*r^3-96*a)-(4+r)*(16*b+c*r^2-16*a)+4*r*(4*b+c*r-2*a) =
     -8*(4-r)*a := by ring
theorem anharmonic (p q : ℝ) : 3*(p-2*q)-(2*p-6*q)=p := by ring

-- Dirichlet Green diagonal relative to the left and right solutions.
theorem optical (b c d : ℝ) :
    (b*c)*(b*d)=b^2*(c*d) := by ring
theorem energy (a b c p q : ℝ)
    (x : a-b=p) (y : b-c=q) (k : q ≤ p) :
    0 ≤ a-2*b+c := by linarith
theorem trial (v e k : ℝ) (h : e ≤ v-k) (he : 0<e) :
    v + k ≤ v^2 / e := by
  rw [le_div_iff₀ he]
  nlinarith [sq_nonneg (v-e),mul_le_mul_of_nonneg_right h he.le]
theorem greenRemainder (v k e : ℝ) (h : 0≤e) :
    v+k ≤ v+k+e := by linarith
theorem traceDet (a b c t : ℝ) (ht : 0≤a+b) (h : a+b ≤ 2*t) :
    a*b-c^2 ≤ t^2 := by
  nlinarith [sq_nonneg (a-b),sq_nonneg c,
    mul_nonneg (sub_nonneg.mpr h) (show 0≤2*t+(a+b) by linarith)]
theorem determinantArea (v x : ℝ) (hv : 0<v) (hx : 0<x)
    (ht : x^2 ≤ (1/v)^2) : v ≤ 1/x := by
  have h : x ≤ 1/v := by nlinarith [one_div_pos.mpr hv]
  rwa [le_div_iff₀ hx,mul_comm,← le_div_iff₀ hv]
theorem diagonalIntegral (x : ℝ) :
    (1-x)^2*x^3/3+x^2*(1-x)^3/3=x^2*(1-x)^2/3 := by ring
theorem volumeCoefficient (x p : ℝ) :
    6*(p^2/2)*(x^2*(1-x)^2/3)=(x*(1-x)*p)^2 := by ring
theorem constantIntegral : (2:ℝ)*(1/3-2/4+1/5)=1/15 := by norm_num
theorem kernelDecomp (x : ℝ) :
    (1-x)^2+x^2+2*x*(1-x)^2+2*x^2*(1-x)=1 := by ring
theorem cauchyStep (a b x y : ℝ) :
    (a*x+b*y)^2+(a*y-b*x)^2=(a^2+b^2)*(x^2+y^2) := by ring
theorem cauchyGrid (s : Finset ℕ) (f g : ℕ → ℝ) :
    (∑ i ∈ s, f i*g i)^2 ≤ (∑ i ∈ s, (f i)^2)*(∑ i ∈ s, (g i)^2) := by
  exact Finset.sum_mul_sq_le_sq_mul_sq s f g
theorem excursion (C S d z F I : ℝ) (h : C^2 ≤ (S*d)^2*z*I)
    (hI : 0≤I) (hf : z ≤ F-1) :
    C^2 ≤ (S*d)^2*(F-1)*I := by
  exact h.trans (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left hf (sq_nonneg _)) hI)
theorem link (C S D F I A B e : ℝ) (hp : 0<A-e*B)
    (h : C^2 ≤ S^2*D*(F-1)*I) (hd : D≤e/(A-e*B))
    (hf : 1≤F) (hi : 0≤I) :
    C^2*(A-e*B) ≤ S^2*e*(F-1)*I := by
  have r := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left ((le_div_iff₀ hp).mp hd) (sq_nonneg S))
    (sub_nonneg.mpr hf)) hi
  nlinarith only [r,mul_le_mul_of_nonneg_right h hp.le]
theorem localSign (p : ℝ) : (-p)^2=p^2 := by ring
theorem reverse (a b c d : ℝ) : a*d+b*c=d*a+c*b := by ring
theorem transferDet (a b c d : ℝ) (h : a*d-b*c=1) :
    d*a-b*c=1 := by linarith
theorem twoCells (a b p q : ℝ) :
    (a*b-p*q)-(b*a-p*q)=0 := by ring
theorem widthSplit (a b p q r s : ℝ) :
    (a*b+p*s)-(a*b+q*r)=p*s-q*r := by ring
theorem radar (a b t x : ℝ) :
    t^2-a*b*x^2=t^2-(a*x)*(b*x) := by ring
theorem shiftBlind (a b x : ℝ) :
    (a+x)-(b+x)=a-b := by ring
theorem phaseAlias (k m n : ℝ) :
    (k+m*n)-k=m*n := by ring
theorem heat (r t k : ℝ) (h : k ≠ 0) :
    (r*k^3)*(t/k)^3=r*t^3 := by field_simp <;> ring
end L374
#print axioms L374.volumeGauge
#print axioms L374.phaseGauge
#print axioms L374.threshold
#print axioms L374.trueCompensator
#print axioms L374.blind
#print axioms L374.scaleWeights
#print axioms L374.forceClock
#print axioms L374.upperD
#print axioms L374.chargeNull
#print axioms L374.ward
#print axioms L374.vacuum
#print axioms L374.cubic
#print axioms L374.anharmonic
#print axioms L374.optical
#print axioms L374.energy
#print axioms L374.trial
#print axioms L374.greenRemainder
#print axioms L374.traceDet
#print axioms L374.determinantArea
#print axioms L374.diagonalIntegral
#print axioms L374.volumeCoefficient
#print axioms L374.constantIntegral
#print axioms L374.kernelDecomp
#print axioms L374.cauchyStep
#print axioms L374.cauchyGrid
#print axioms L374.excursion
#print axioms L374.link
#print axioms L374.localSign
#print axioms L374.reverse
#print axioms L374.transferDet
#print axioms L374.twoCells
#print axioms L374.widthSplit
#print axioms L374.radar
#print axioms L374.shiftBlind
#print axioms L374.phaseAlias
#print axioms L374.heat
namespace L374
def Lambda (u a b : ℝ) := u*Real.exp (-2*Real.pi/(b*a))
theorem transmutation (u a b k : ℝ) :
    Lambda (k*u) a b=k*Lambda u a b := by unfold Lambda; ring
theorem higgs (u y v k : ℝ) : (k*u)*v*y/Real.sqrt 2 = k*(u*v*y/Real.sqrt 2) := by ring
theorem numberScale (r u k : ℝ) (h : r=u^4) :
    k^4*r=(k*u)^4 := by rw [h]; ring
theorem allRatios {ι : Type} (w : ι → ℤ) (X : ι → ℝ) (u k : ℝ)
    (hk : k ≠ 0) (F : (ι → ℝ) → ℝ) :
    F (fun i => k^(w i)*X i/(k*u)^(w i))=F (fun i => X i/u^(w i)) := by
  congr 1
  funext i
  rw [mul_zpow]
  exact mul_div_mul_left _ _ (zpow_ne_zero (w i) hk)
theorem arbitraryCharge (a b s : ℝ) :
    (a+b*s)-a=b*s := by ring
theorem nonselection (a b c : ℝ) (h : b ≠ c) :
    a+b*0=a+c*0 ∧ a+b*1≠a+c*1 := by simp [h]
theorem thermalInvariant (r s k : ℝ) (h : k ≠ 0) :
    (s*k^3)/(r*k^4)*k=s/r := by
  rw [div_mul_eq_mul_div,show s*k^3*k=s*k^4 by ring]
  exact mul_div_mul_right s r (pow_ne_zero _ h)
theorem opticalScalar (a v f : ℝ) (ha : 0<a) (hv : 0<v)
    (h : a ≤ 1/v) (j : v ≥ f) : f ≤ 1/a := by
  apply j.trans
  rw [le_div_iff₀ ha,mul_comm]
  exact (le_div_iff₀ hv).mp h
end L374
#print axioms L374.transmutation
#print axioms L374.higgs
#print axioms L374.numberScale
#print axioms L374.allRatios
#print axioms L374.arbitraryCharge
#print axioms L374.nonselection
#print axioms L374.thermalInvariant
#print axioms L374.opticalScalar
