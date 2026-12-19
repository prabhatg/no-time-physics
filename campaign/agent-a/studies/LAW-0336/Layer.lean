import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.Positivity
import Mathlib.Data.List.Basic
namespace Layer
noncomputable section
variable (p x y a b c d f g h k u v : ℝ)

def q (p : ℝ) := 1-9*p+8*p*(p+1)-4*p*(p+1)*(p+2)/3

theorem zeros : q p = -4/3*(p-1/2)*(p-1)*(p-3/2) := by unfold q;ring

def six (p : ℝ) := 16-344*p+1536*p*(p+1)/2-2744*p*(p+1)*(p+2)/6+
  2176*p*(p+1)*(p+2)*(p+3)/24-640*p*(p+1)*(p+2)*(p+3)*(p+4)/120

theorem squared : six p = (4-2*p)^2*q p := by unfold six q;ring
theorem sixZeros : six (1/2)=0 ∧ six 1=0 ∧ six (3/2)=0 ∧ six 2=0 := by
  norm_num [six]
theorem singleZeroDeriv : (4-2*2)*b-2*a= -2*a := by ring
theorem doubleZeroDeriv : (4-2*2)^2*b-4*(4-2*2)*a=0 := by ring
theorem newtonSlope : (4-2*(3/2))^2*a=a := by ring
theorem bulkSlope : (4-2*1)^2*a=4*a := by ring
theorem onlyAffine (h₁ : a+3*b/2=1) (h₂ : a+2*b=0) :
    a=4 ∧ b= -2 := by constructor <;> linarith
theorem onlyQuadratic (h₁ : a+3*b/2+9*c/4=1) (h₂ : a+2*b+4*c=0)
    (h₃ : b+4*c=0) : a=16 ∧ b= -16 ∧ c=4 := by
  refine ⟨?_,?_,?_⟩ <;> linarith

-- The residue of (1/2) Beta(j+1/2,1-2p) at p=2.
def r (j : ℝ) := (j-1/2)*(j-3/2)*(j-5/2)/24
def rt : ℝ := (-15*r 0+795*r 1-1265*r 2-4459*r 3)/1512000
def rc : ℝ := ((505*4+55*2)*r 1+(-530*4-2830*2)*r 2+
  (241*4-1809*2+16800)*r 3)/63000
theorem relativeLogs : (a*rc)/(3/2)=32*((a*rt)/(-1/2)) := by
  unfold rc rt r;ring
theorem universalImpliesCancel (e : (a*rc)/(3/2)=(a*rt)/(-1/2)) : a=0 := by
  norm_num [rc,rt,r] at e
  linarith
theorem smoothRival (e : a=32*b) (h : b≠0) : a≠b := by
  intro he;apply h;linarith

theorem reachCancel (h : x=4*c*y) : x-4*c*y=0 := by linarith
theorem expansion (s : ℝ) :
    (a+s*b+s^2*c)^2=a^2+2*s*a*b+s^2*(b^2+2*a*c)+s^3*(2*b*c+s*c^2) := by ring

-- Finite-dimensional optimality for an arbitrary list of affine constraints.
theorem optimal {ι κ : Type} [Fintype ι] [Fintype κ]
    (A : κ → ι → ℝ) (w z : ι → ℝ) (m : κ → ℝ)
    (stationary : ∀ i, w i = ∑ j, m j * A j i)
    (feas : ∀ j, ∑ i, A j i * (z i-w i) = 0) :
    (∑ i, (z i)^2) = (∑ i, (w i)^2) + ∑ i, (z i-w i)^2 := by
  have cross : ∑ i, w i*(z i-w i)=0 := by
    calc
      _ = ∑ i, (∑ j, m j*A j i)*(z i-w i) := by
         apply Finset.sum_congr rfl
         intro i _
         exact congrArg (fun t => t*(z i-w i)) (stationary i)
      _ = ∑ j, m j*(∑ i, A j i*(z i-w i)) := by
         simp only [Finset.sum_mul,Finset.mul_sum,mul_assoc]
         rw [Finset.sum_comm]
      _ = 0 := by simp [feas]
  calc
    _ = (∑ i, (w i)^2) + ∑ i, ((z i-w i)^2 + 2*(w i*(z i-w i))) := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro i _
        ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, cross];ring

theorem shift (s : ℝ) : (b+s*a)^2-2*a*(c+s*b+s^2*a/2)=b^2-2*a*c := by ring
theorem pure : (x*a)^2-2*a*(x^2*a/2)=0 := by ring
theorem twoPaths : (x*a+y*b)^2-2*(a+b)*(x^2*a/2+y^2*b/2) = -a*b*(x-y)^2 := by ring
theorem opposite (e : a*b<0) (d : x≠y) : 0 < -a*b*(x-y)^2 := by
  rw [neg_mul]
  exact mul_pos (neg_pos.mpr e) (sq_pos_of_ne_zero (sub_ne_zero.mpr d))
theorem color (e : x^2=3/2) : (x^2+(-x)^2+0^2)/3=1 ∧ (x^4+(-x)^4+0^4)/3=3/2 := by
  constructor
  · nlinarith
  · have f : x^4=(x^2)^2 := by ring
    nlinarith
theorem paired (h₁ : x<0) (h₂ : y>0) : x-y<0 := by linarith
theorem formScale (e : a≠0) : (a^2*b)/(a^2*c)=b/c := by
  rw [mul_div_mul_left _ _ (pow_ne_zero 2 e)]
theorem noRate (f : x<y) : (2+x)*(2-y)<(2+y)*(2-x) := by linarith
end
end Layer
namespace Layer
noncomputable section
variable (x y m t r s a b k : ℝ)

theorem shellGap (ha : t/2 < a) (hb : t/2 < b)
    (hr : a+b ≤ r) : t < r := by linarith
theorem shellMean : ((1-(1/2:ℝ)^5)/5)/((1-(1/2:ℝ)^4)/4) = 62/75 := by norm_num
theorem shellVolume : (1-(1/2:ℝ)^4)/3=5/16 := by norm_num
theorem pointRate (e : 6*t*k=m^2*x) (h : t>0) (u : m>0) (v : x>0) : k>0 := by
  have H : m^2*x>0 := by positivity
  nlinarith
theorem varianceBound (h : 0<k) (i : r≤s) : k*r ≤ k*s := mul_le_mul_of_nonneg_left i h.le
theorem stripMoment (x : ℝ) :
    1-9*x+8*x*(x+1)-4*x*(x+1)*(x+2)/3 = -(x-1)*(2*x-3)*(2*x-1)/3 := by ring
theorem LatticeShift {ι : Type} (S : Finset ι) (w h g : ι → ℝ) :
    (∑ i ∈ S, w i * (h i-g i)) = (∑ i ∈ S, w i*h i) - ∑ i ∈ S, w i*g i := by
  simp only [mul_sub,Finset.sum_sub_distrib]
theorem sameUnits (h : r>0) (e : r*x^2=1) (f : r*y^2=1) (u : x>0) (v : y>0) :
    x=y := by
  have z : x^2=y^2 := mul_left_cancel₀ h.ne' (e.trans f.symm)
  nlinarith
end
end Layer
#print axioms Layer.zeros
#print axioms Layer.squared
#print axioms Layer.sixZeros
#print axioms Layer.singleZeroDeriv
#print axioms Layer.doubleZeroDeriv
#print axioms Layer.newtonSlope
#print axioms Layer.bulkSlope
#print axioms Layer.onlyAffine
#print axioms Layer.onlyQuadratic
#print axioms Layer.relativeLogs
#print axioms Layer.universalImpliesCancel
#print axioms Layer.smoothRival
#print axioms Layer.reachCancel
#print axioms Layer.expansion
#print axioms Layer.optimal
#print axioms Layer.shift
#print axioms Layer.pure
#print axioms Layer.twoPaths
#print axioms Layer.opposite
#print axioms Layer.color
#print axioms Layer.paired
#print axioms Layer.formScale
#print axioms Layer.noRate
#print axioms Layer.shellGap
#print axioms Layer.shellMean
#print axioms Layer.shellVolume
#print axioms Layer.pointRate
#print axioms Layer.varianceBound
#print axioms Layer.stripMoment
#print axioms Layer.LatticeShift
#print axioms Layer.sameUnits
