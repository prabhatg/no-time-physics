import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Cycle
-- Real part of phase-corrected off-diagonal contribution for each guessed word.
theorem pair (x p q : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (h : x^2 ≤ p*q) :
    x ≤ (p+q)/2 := by
  by_contra! hc
  nlinarith [sq_nonneg (p-q), mul_pos (show 0 < 2*x-(p+q) by linarith)
    (show 0 < 2*x+(p+q) by linarith)]

theorem normalizedPair {ι : Type} (w : Finset ι) (p q x : ι → ℝ)
    (hnp : ∀ i ∈ w, 0 ≤ p i) (hnq : ∀ i ∈ w, 0 ≤ q i)
    (hp : ∑ i ∈ w, p i = 1) (hq : ∑ i ∈ w, q i = 1)
    (hx : ∀ i ∈ w, (x i)^2 ≤ p i*q i) : ∑ i ∈ w, x i ≤ 1 := by
  have z := Finset.sum_le_sum (s:=w) (f:=x) (g:= fun i => (p i+q i)/2)
    (fun i h => pair _ _ _ (hnp i h) (hnq i h) (hx i h))
  simp only [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib, hp, hq] at z
  linarith

theorem block {ι : Type} (s : Finset ι) (a : ι → ℝ) (f : ι → ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hf : ∀ i ∈ s, ∀ j ∈ s, f i j ≤ 1) :
    (∑ i ∈ s, ∑ j ∈ s, a i * a j * f i j) ≤ (∑ i ∈ s, a i)^2 := by
  rw [sq, Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i hi
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro j hj
  exact mul_le_of_le_one_right (mul_nonneg (ha i hi) (ha j hj)) (hf i hi j hj)

theorem wordStep (c s f g : ℝ) (h : c^2+s^2=1) :
    ((c*f+s*g)^2+(c*f-s*g)^2)/2 = f^2+s^2*(g^2-f^2) := by
  linarith [congrArg (fun t : ℝ => t*f^2) h]

theorem avgPower (p m v b N : ℝ) (h : v = m-p^2) (hb : b=N*p*(1-p)+N*(N-1)*v) :
    b=N*(p-m)+N^2*v := by
  linarith [congrArg (fun t : ℝ => N*t) h]

theorem twoCopies (p d : ℝ) :
    ((p+d)^2+(p-d)^2)/2-p^2 = d^2 := by ring

theorem exactReturn (x g b : ℝ) (hg : 0<g) (h : g*x=g) (hb : b^2 ≤ 2*(1-x)) :
    b=0 := by
  have hx : x = 1 := mul_left_cancel₀ (ne_of_gt hg) (by linarith : g*x=g*1)
  nlinarith

theorem minimumLoss (v t u e z g : ℝ) (hv : v*t ≤ e+u) (he : e < v*t)
    (hg : 0<g) (hz : g*u^2 ≤ 2*(2*z+e)) : g*(v*t-e)^2 ≤ 2*(2*z+e) := by
  have h : (v*t-e)^2 ≤ u^2 := by
    nlinarith [mul_nonneg (show 0 ≤ u-(v*t-e) by linarith) (show 0 ≤ u+(v*t-e) by linarith)]
  exact le_trans (mul_le_mul_of_nonneg_left h hg.le) hz

theorem inventory (e r new old dt : ℝ) (h : new-old=dt*(r-e)) (he : new=old)
    (ht : 0 < dt) : r=e := by
  have h0 : dt*(r-e)=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h0).resolve_left (ne_of_gt ht))

theorem resetDensity (T S V rho : ℝ) (hv : 0<V) (h : T*S=rho*V) : T*S/V=rho :=
  (div_eq_iff (ne_of_gt hv)).mpr h

theorem hubbleCut (f x w : ℝ) (hf : 0<f) (_hu : f<1) (hx : 0<x)
    (h : f*x*(1+w)=f*x) : w=0 := by
  have h0 : f*x*w=0 := by linarith
  exact (mul_eq_zero.mp h0).resolve_left (ne_of_gt (mul_pos hf hx))

theorem triple (a b p : ℝ) :
    ((p+a)^3+(p-a)^3)/2-((p+b)^3+(p-b)^3)/2 = 3*p*(a^2-b^2) := by ring

theorem gateCancel (x y c s : ℝ) (h : c^2+s^2=1) :
    c*(c*x-s*y)+s*(s*x+c*y)=x := by
  linarith [congrArg (fun z : ℝ => z*x) h]

#print axioms pair
#print axioms normalizedPair
#print axioms block
#print axioms wordStep
#print axioms avgPower
#print axioms twoCopies
#print axioms exactReturn
#print axioms minimumLoss
#print axioms inventory
#print axioms resetDensity
#print axioms hubbleCut
#print axioms triple
#print axioms gateCancel
end Cycle

namespace Cycle
theorem spectralLeak (w x y v : ℝ) (hw : w ≤ 1)
    (hy : x ≤ (1-w)*y) (hv : y-x ≤ v) : w*x ≤ (1-w)*v := by
  nlinarith [mul_le_mul_of_nonneg_left hv (sub_nonneg.mpr hw)]

theorem weightedLeak (x y c s : ℝ) :
    (s*x+c*y)^2 + (c*x-s*y)^2 = (s^2+c^2)*(x^2+y^2) := by ring

theorem signReturn (w c s a b u v e z : ℝ)
    (hw : 0 < w) (_hn : w ≤ 1)
    (hc : c^2+s^2=1) (he : e=c^2*u+s^2*v)
    (ha : w*a^2 ≤ (1-w)*u) (hb : w*b^2 ≤ (1-w)*v)
    (hz : z = 2*c*s*(a+b)) :
    w*z^2 ≤ 4*(1-w)*e := by
  have h1 := weightedLeak (c*a) (s*b) c s
  have h2 : (c*s*(a+b))^2 ≤ (c*a)^2+(s*b)^2 := by
    rw [show s^2+c^2=1 by linarith] at h1
    nlinarith [sq_nonneg (c*(c*a)-s*(s*b))]
  rw [hz, he]
  nlinarith [mul_le_mul_of_nonneg_left h2 hw.le,
    mul_le_mul_of_nonneg_left ha (sq_nonneg c), mul_le_mul_of_nonneg_left hb (sq_nonneg s)]

theorem coherentLoss (w u v : ℝ) (hw : 0<w) (_hv : 0≤v)
    (hu : w*u^2 ≤ 4*(1-w)*v) (hzero : v=0) : u=0 := by
  rw [hzero,mul_zero] at hu
  by_contra hn
  exact (not_lt.mpr hu) (mul_pos hw (sq_pos_of_ne_zero hn))

#print axioms spectralLeak
#print axioms weightedLeak
#print axioms signReturn
#print axioms coherentLoss
end Cycle
