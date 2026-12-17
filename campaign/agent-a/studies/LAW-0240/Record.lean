import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RecordCost

theorem meanSquare {ι : Type} (s : Finset ι) (p x : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (ht : ∑ i ∈ s, p i = 1) :
    (∑ i ∈ s, p i * x i)^2 ≤ ∑ i ∈ s, p i * (x i)^2 := by
  let a := ∑ i ∈ s, p i * x i
  have h := Finset.sum_le_sum (s := s) (f := fun i => p i * x i * (2*a) - p i * a^2)
    (g := fun i => p i * (x i)^2) (fun i hi => by
      dsimp only
      nlinarith [mul_nonneg (hp i hi) (sq_nonneg (x i-a))])
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, ← Finset.sum_mul, ht] at h
  dsimp [a] at h
  linarith

theorem diskAverage {ι : Type} (s : Finset ι) (p u v : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (ht : ∑ i ∈ s, p i = 1)
    (he : ∀ i ∈ s, (u i)^2+(v i)^2 ≤ 73/4) :
    (∑ i ∈ s, p i * u i)^2 + (∑ i ∈ s, p i * v i)^2 ≤ 73/4 := by
  have h := add_le_add (meanSquare s p u hp ht) (meanSquare s p v hp ht)
  rw [← Finset.sum_add_distrib] at h
  have h' := Finset.sum_le_sum (s := s)
    (f := fun i => p i * (u i)^2 + p i * (v i)^2) (g := fun i => p i * (73/4))
    (fun i hi => by dsimp only; rw [← mul_add]; exact mul_le_mul_of_nonneg_left (he i hi) (hp i hi))
  rw [← Finset.sum_mul, ht, one_mul] at h'
  exact le_trans h h'

theorem diskIdentity (x d c : ℝ) (hm : x^2+d^2+c^2=1) :
    16*(1-d^2) + 9/4*(x^2+d^2) + 12*c*d = 73/4-(4*d-3*c/2)^2 := by
  linarith

theorem sharp (i d c l a b e : ℝ)
    (hi : 0 ≤ i) (hd : 3/5 ≤ d) (hl : 0 ≤ l) (hb : 0 ≤ b)
    (hl2 : l^2=1-25*i/9) (hc : c^2+d^2+16*i/9 ≤ 1)
    (ha : a^2+(4*d-3*c/2)^2 ≤ 73/4)
    (hb2 : b^2+(12/5-6*l/5)^2=73/4) (he : e=41/10-a) :
    41/10-b ≤ e := by
  have h1 : l ≤ 1 := by nlinarith
  have h2 : c ≤ 4*l/5 := by
    by_contra! hn
    nlinarith [mul_pos (show 0<c-4*l/5 by linarith) (show 0<c+4*l/5 by linarith),
      sq_nonneg (d-3/5)]
  have h3 : 0 ≤ (4*d-3*c/2)^2 - (12/5-6*l/5)^2 := by
    nlinarith [mul_nonneg (show 0 ≤ (4*d-3*c/2)-(12/5-6*l/5) by linarith)
      (show 0 ≤ (4*d-3*c/2)+(12/5-6*l/5) by linarith)]
  by_contra! hn
  nlinarith [mul_pos (show 0 < a-b by linarith) (show 0 < a+b by linarith)]

theorem attain (l w : ℝ) (h : l^2+w^2=1) :
    (16/5+9*l/10)^2+(3*w/2)^2+(12/5-6*l/5)^2=73/4 := by linarith

theorem informationCost (D v gap I E : ℝ) (hD : 0 ≤ D) (hg : 0 ≤ gap)
    (hi : I ≤ 4*D*v) (he : gap*v ≤ E) : gap*I ≤ 4*D*E := by
  nlinarith [mul_le_mul_of_nonneg_left hi hg, mul_le_mul_of_nonneg_left he hD]

theorem hiddenCopy (K V : ℝ) (hk : 0 < K) (hv : 0 < V) :
    K*V=(K/2)*(V+V) ∧ K/2≠K ∧ V+V≠V := by
  exact ⟨by ring, by linarith, by linarith⟩

theorem totalMeter (K J T : ℝ) (ht : 0<T) (h : K*T=J*T) : K=J :=
  mul_right_cancel₀ (ne_of_gt ht) h

theorem absoluteGate (a b t : ℝ) (ha : 0<a) (hb : 0<b) (ht : 0<t)
    (he : a^4*t=b^4*t) : a=b := by
  have h := mul_right_cancel₀ (ne_of_gt ht) he
  have h1 : (a^2-b^2)*(a^2+b^2)=0 := by linarith
  have h2 := (mul_eq_zero.mp h1).resolve_right (by nlinarith)
  nlinarith

theorem auxiliary (k j sound scalar : ℝ) (hk : k≠0)
    (hs : 4*k*sound=j^2) (hp : k*scalar= -j^2) : scalar+4*sound=0 := by
  apply (mul_eq_zero.mp (show k*(scalar+4*sound)=0 by linarith)).resolve_left hk

theorem repair (m k b u : ℝ) (hb : 0<b)
    (hk : 8*k=3*b*m) (hu : 3*b*u=2*k) : 4*u=m := by
  apply mul_left_cancel₀ (ne_of_gt hb)
  linarith

theorem redshift (a x : ℝ) (ha : 0≤a) (h : a≤1) :
    a^2*(1+x^2) ≤ 1+(a*x)^2 ∧ 1+(a*x)^2 ≤ 1+x^2 := by
  constructor
  · nlinarith
  · nlinarith [mul_nonneg (show 0 ≤ 1-a^2 by nlinarith) (sq_nonneg x)]

#print axioms meanSquare
#print axioms diskAverage
#print axioms diskIdentity
#print axioms sharp
#print axioms attain
#print axioms informationCost
#print axioms hiddenCopy
#print axioms totalMeter
#print axioms absoluteGate
#print axioms auxiliary
#print axioms repair
#print axioms redshift
end RecordCost
