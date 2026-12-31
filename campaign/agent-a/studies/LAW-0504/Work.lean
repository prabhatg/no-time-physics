import Mathlib
namespace L504
open Finset
theorem dual (u e p : ℝ) (a : 0 ≤ p) (b : p ≤ 1) :
    (u-e)*p ≤ max (u-e) 0 := by
  rcases le_total e u with h|h
  · exact le_trans (by nlinarith : (u-e)*p ≤ u-e) (le_max_left _ _)
  · exact le_trans (by nlinarith : (u-e)*p ≤ 0) (le_max_right _ _)

theorem flux {ι : Type} (s : Finset ι) (e p : ι → ℝ) (u : ℝ)
    (h : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1) :
    ∑ i ∈ s, (u-e i)*p i ≤ ∑ i ∈ s, max (u-e i) 0 :=
  sum_le_sum fun i hi => dual u (e i) (p i) (h i hi).1 (h i hi).2

theorem ceiling (I K w n : ℝ) (h : w*n=2*I)
    (b : (2*w/3)*n-I ≤ K*(2*w/3)^4/12) : 81*I ≤ 4*K*w^4 := by
  linarith

theorem optimal (t : ℝ) : 0 ≤ 27*t^4-32*t+16 := by
  have e : 27*t^4-32*t+16=(3*t-2)^2*((t+2/3)^2*3+8/3) := by ring
  rw [e]
  positivity

theorem shell (a b k : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hk : a+b=k) : a*b=(k^2-a^2-b^2)/2 ∧ 0 < a*b := by
  subst k
  exact ⟨by ring, mul_pos ha hb⟩

theorem phase (a b t : ℝ) :
    2*(t/2+a*(t/2)^3+b*(t/2)^5)=t+a*t^3/4+b*t^5/16 := by ring

theorem ladder (n d : ℝ) (h : 0 < n) (hd : 0 < d) :
    (n+1)*(1-n/d) < n+1 := by
  have a : 0 < (n+1)*(n/d) := by positivity
  linarith

theorem variance (a b w : ℝ) :
    w*a^2+(1-w)*b^2-(w*a+(1-w)*b)^2=w*(1-w)*(a-b)^2 := by ring

theorem shear (s t : ℝ) (hs : s ≠ 0) (ht : 0 < t) :
    1-s^2*t < 1 := by
  have a := mul_pos (sq_pos_of_ne_zero hs) ht
  linarith

theorem ward (x y z u : ℝ) :
    (1-y)*((u+x+y+z)-y)-(1-y)*((1-x)*(u+x+y+z)-(1-2*x)*y)
    = x*(1-y)*(u+x-y+z) := by ring

theorem symmGap (x y z u : ℝ) :
    x*(1-y)*(u+x-y+z)+x*(1-z)*(u+x-z+y)
    = x*((2-y-z)*(u+x)+(y-z)^2) := by ring

theorem strictGap (x y z u : ℝ) (hx : 0 < x) (hy : y < 1) (hz : z < 1)
    (hu : 0 ≤ u) : 0 < x*((2-y-z)*(u+x)+(y-z)^2) := by
  have a : 0 < 2-y-z := by linarith
  positivity

theorem slower (e b v : ℝ) (he : 0 < e) (g : b < e) (hv : e*v^2=b) :
    v < 1 := by
  by_contra! h
  have a : 1 ≤ v^2 := by nlinarith
  nlinarith

theorem fixedCost (a d : ℝ) (h : a^2+d^2=1) :
    (a+d)^2+(a-d)^2=2 := by nlinarith

theorem dimer (x a d : ℝ) (h : a^2+d^2=1) :
    a^2*x+d^2*(1-x)=x+d^2*(1-2*x) := by
  rw [show a^2=1-d^2 by linarith]
  ring

theorem lowering (x p q : ℝ) (h : p^2-q^2=2*x-1) (hp : 0 < p) (hq : 0 < q)
    (hn : p ≠ q) : 0 < (1-2*x)/p+(2*x-1)/q := by
  have a : 0 < (p-q)^2*(p+q) := mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hn)) (by linarith)
  rw [show 1-2*x= -(p^2-q^2) by linarith, ← h]
  field_simp
  nlinarith

theorem threshold (m v E : ℝ) (h : E^2*(1-v^2)>m^2) :
    E^2-m^2 > E^2*v^2 := by linarith

theorem moment (u : ℝ) :
    (3/8+u*(1/2))*(2-1/2-1/2)+(1/2)*(2*(3/8)-2*(1/2)^2)=(1+u)/2 := by ring

theorem integratedFloor (D u : ℝ) (h : 0 ≤ u)
    (bound : (1+u)/2 ≤ 512*D) : 1/1024 ≤ D := by linarith

theorem noDilution (D v Z : ℝ) (gap : 1/1024 ≤ D)
    (coupling : Z ≤ 11) (sub : v ≤ 1) (rel : v*D=Z*(1-v^2)) :
    v < 24999/25000 := by
  by_contra! a
  have t : 0 ≤ 1-v^2 := by nlinarith
  have b : 0 ≤ (11-Z)*(1-v^2) := mul_nonneg (by linarith) t
  have c : 0 ≤ v*(D-1/1024) := mul_nonneg (by linarith) (by linarith)
  nlinarith [sq_nonneg (v-24999/25000)]

end L504

#print axioms L504.dual
#print axioms L504.flux
#print axioms L504.ceiling
#print axioms L504.optimal
#print axioms L504.shell
#print axioms L504.phase
#print axioms L504.ladder
#print axioms L504.variance
#print axioms L504.shear
#print axioms L504.ward
#print axioms L504.symmGap
#print axioms L504.strictGap
#print axioms L504.slower
#print axioms L504.fixedCost
#print axioms L504.dimer
#print axioms L504.lowering
#print axioms L504.threshold
#print axioms L504.moment
#print axioms L504.integratedFloor
#print axioms L504.noDilution
