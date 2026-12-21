import Mathlib
noncomputable section
namespace L372
open Finset
-- Ward test on a (5/3,4/3) boost. Rotations and parity remove cross terms.
theorem boostRigid (T S : ℝ)
    (h : T*(5/3)^2 - S*(4/3)^2 = T) : T=S := by linarith
theorem bilinear (a b t x : ℝ) :
    (a*((5*t+4*x)/3)^2-b*((4*t+5*x)/3)^2)-(a*t^2-b*x^2)
      =(a-b)*(16*t^2+40*t*x+16*x^2)/9 := by ring
theorem cone (a t x : ℝ) (h : a ≠ 0) (p : a*t^2-a*x^2=0) :
    t^2=x^2 := by
  apply mul_left_cancel₀ h
  linarith

theorem clock (w k : ℝ) :
    (1-w^2+k*(w^2+3*w))/6=5/2*((1+18*w+5*w^2)/15)+(k-6)*(w^2+3*w)/6 := by ring
theorem sign (P k : ℝ) (h : P>0) (hk : k>6) : (k-6)*P>0 :=
  mul_pos (sub_pos.mpr hk) h
theorem nullStress (g d m : ℝ) :
    1/2+g+m-2*d+(g^2-2*m)/2=(1+g)^2/2-2*d := by ring
theorem preferred (g d : ℝ) :
    (1+g)^2/2-2*d=(g-1)+(g-1)^2/2-(8*(d-1)-4*(g-1))/4 := by ring
theorem crossClosure (a : ℝ) :
    (1+(1:ℝ))^2/2-2*(1-a/2)=a := by ring

theorem opticalGap (x : ℝ) : 4*x*(1+x)^2-16*x^2=4*x*(1-x)^2 := by ring
theorem opticalPositive (x : ℝ) (hx : 0<x) (hy : x<1) :
    0 < 4*x*(1+x)^2-16*x^2 := by
  rw [opticalGap]
  have h : 0 < 1-x := by linarith
  positivity
theorem weightedGap (s : Finset ℕ) (w : ℕ → ℝ) (x : ℝ) :
    ∑ i ∈ s, w i*(4*x*(1+x)^2-16*x^2) =
      (∑ i ∈ s, w i)*(4*x*(1-x)^2) := by rw [opticalGap, Finset.sum_mul]
theorem noPositiveCancellation (s : Finset ℕ) (w : ℕ → ℝ)
    (h : ∀ i ∈ s, 0 ≤ w i) (j : ℕ) (hj : j ∈ s) (p : 0 < w j) :
    0 < (∑ i ∈ s, w i)/3 := by
  have g : w j ≤ ∑ i ∈ s, w i := Finset.single_le_sum h hj
  linarith
theorem integratedGap : (4:ℝ)*(1/2-2/3+1/4)=1/3 := by norm_num
theorem scalarFloor (x : ℝ) :
    4/3+2*x/3+4*x^2/5 ≥ 43/36 := by nlinarith [sq_nonneg (12*x+5)]
theorem massFloor (x : ℝ) :
    4/3-5*x/3+8*x^2 ≥ 359/288 := by nlinarith [sq_nonneg (48*x-5)]
theorem twoScales (x y c b : ℝ) (h : x ≠ y)
    (p : c+b*x=0) (q : c+b*y=0) : b=0 := by
  have z : b*(x-y)=0 := by linear_combination p-q
  exact (mul_eq_zero.mp z).resolve_right (sub_ne_zero.mpr h)
theorem mixture (r x y : ℝ) :
    2*r*(x*(y-x)+y*(x-y)) = -2*r*(x-y)^2 := by ring
theorem dual (w v x y : ℝ) : w*(y-x)+v*(x-y)=(v-w)*x+(w-v)*y := by ring

theorem twoRecoil (d x y k l : ℝ) (hd : d ≠ 0) (hk : k ≠ l)
    (a : d*x+k*y=0) (b : d*x+l*y=0) : x=0 ∧ y=0 := by
  have z : (k-l)*y=0 := by linear_combination a-b
  have t : y=0 := (mul_eq_zero.mp z).resolve_left (sub_ne_zero.mpr hk)
  rw [t,mul_zero,add_zero] at a
  exact ⟨(mul_eq_zero.mp a).resolve_left hd,t⟩
theorem hiddenStore (x c : ℝ) : x+(c+1)*(-x)+c*x=0 := by ring
theorem commonUnit (x y s : ℝ) (hs : s ≠ 0) : (s*x)/(s*y)=x/y := by
  exact mul_div_mul_left x y hs
theorem boundTrace (m a b : ℝ) :
    m*(1+a+b)-m*(1-a+b)=2*m*a := by ring
theorem nuclearElimination (w x n : ℝ) :
    w*(w*x+(1-w)*n)-(1-w)*((1-w)*x+w*n)=(2*w-1)*x := by ring
theorem lengthRival (L d v e : ℝ) :
    (1+e)*L+(d-e*L)=L+d ∧ (1+e)*L*v=L*((1+e)*v) := by constructor <;> ring
theorem closedRecord (V H W : ℝ) : V-H-W+H+W=V := by ring
theorem coneTuning (a b : ℝ) :
    (a+b)-(a+0)=b := by ring
theorem kineticMismatch (x : ℝ) : (4-5/3)*x=7*x/3 := by ring
theorem projectedPower (a : ℝ) : 1-a/2+a/12=1-5*a/12 := by ring
end L372
#print axioms L372.boostRigid
#print axioms L372.bilinear
#print axioms L372.cone
#print axioms L372.clock
#print axioms L372.sign
#print axioms L372.nullStress
#print axioms L372.preferred
#print axioms L372.crossClosure
#print axioms L372.opticalGap
#print axioms L372.opticalPositive
#print axioms L372.weightedGap
#print axioms L372.noPositiveCancellation
#print axioms L372.integratedGap
#print axioms L372.scalarFloor
#print axioms L372.massFloor
#print axioms L372.twoScales
#print axioms L372.mixture
#print axioms L372.dual
#print axioms L372.twoRecoil
#print axioms L372.hiddenStore
#print axioms L372.commonUnit
#print axioms L372.boundTrace
#print axioms L372.nuclearElimination
#print axioms L372.lengthRival
#print axioms L372.closedRecord
#print axioms L372.coneTuning
#print axioms L372.kineticMismatch
#print axioms L372.projectedPower
