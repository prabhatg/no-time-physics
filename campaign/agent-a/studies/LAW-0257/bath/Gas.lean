import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Gas

theorem pair (a b f : ℝ) : -a*f-b*f+a*f+b*f=0 := by ring
theorem charge (f : ℝ) : (-1:ℝ)*f+f=0 := by ring
theorem inelastic (e f : ℝ) : (-3*e-e+2*e+e+e)*f=0 := by ring
theorem elastic (e f : ℝ) : (-3*e-e+2*e+2*e)*f=0 := by ring
theorem transfer (f k : ℝ) : -(f*k) + k*f = 0 := by ring
theorem balance (u v logu logv k : ℝ) (p : 0≤k)
 (l : u≤v → logu≤logv) (r : v≤u → logv≤logu) :
  0 ≤ k*((u-v)*(logu-logv)) := by
  apply mul_nonneg p
  rcases le_total u v with a|a
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr a) (sub_nonpos.mpr (l a))
  · exact mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr (r a))

theorem reaction (x y p q : ℝ) (a : x*(1-p)=p*(1+x))
    (b : y*(1-q)=q*(1+y)) :
    x*y*(1-p)*(1-q)=p*q*(1+x)*(1+y) := by
  calc
    _ = x*(1-p)*(y*(1-q)) := by ring
    _ = _ := by rw [a,b];ring

theorem affinity (a b r s : ℝ) :
 (-a*r-b*r+a*s+b*s) = (a+b)*(s-r) := by ring
theorem iso (x y : ℝ) : (x/2+y/2)-x=(y-x)/2 := by ring
theorem meanMatch (x n : ℝ) : x/2*n/2 + (3*x/2)*n/2=x*n := by ring
theorem shells (c h : ℝ) : (c-2*h)+h+h=c := by ring
theorem reduced (c h : ℝ) :
 ((c-2*h)*(1-h))^2-(h*(1+(c-2*h)))^2=(c-h)*(c-3*h-2*c*h+4*h^2) := by ring
theorem slope (c h : ℝ) (p : h≤1/2) (q : 1<c) : -3-2*c+8*h<0 := by linarith
theorem equilibrium (x h : ℝ) (p : 0≤x) (q : x*(1-h)=h*(1+x)) :
  h<1/2 := by
  by_contra a
  have b : 1/2≤h := le_of_not_gt a
  nlinarith
theorem chargedCap (x h c : ℝ) (p : 0≤x) (q : x*(1-h)=h*(1+x))
 (s : 4<c) : 4*(2*h)<c := by
  linarith [equilibrium x h p q]
#print axioms pair
#print axioms charge
#print axioms inelastic
#print axioms elastic
#print axioms transfer
#print axioms balance
#print axioms reaction
#print axioms affinity
#print axioms iso
#print axioms meanMatch
#print axioms shells
#print axioms reduced
#print axioms slope
#print axioms equilibrium
#print axioms chargedCap
end Gas
