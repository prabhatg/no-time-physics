import Mathlib

namespace L498
open Finset
variable {ι : Type*} (s : Finset ι)
variable (a b c d e f g h k m p q r t u v w x y z : ℝ)

-- Real and imaginary matrix elements may be listed separately.
theorem transfer (wt P H : ι → ℝ)
    (hs : ∀ i ∈ s, wt i * H i = 0) :
    (∑ i ∈ s, wt i * (H i + v * P i)^2) =
      v^2 * ∑ i ∈ s, wt i * (P i)^2 := by
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  linear_combination (H i + 2*v*P i) * hs i hi

theorem boost (hm : 0 < m) :
    (p+q)^2/(2*m)-p^2/(2*m)=(q/m)*p+q^2/(2*m) := by field_simp <;> ring
theorem velocity (hm : 0 < m) :
    (q/m)^2=2*(q^2/(2*m))/m := by field_simp <;> ring
theorem pureTransfer (hm : 0 < m) (hh : 0 < h) :
    h^2*((q/m)^2*(4*(2*m*k)/h^2))=16*(q^2/(2*m))*k := by field_simp <;> ring
theorem kineticCap (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a-b)^2 ≤ (a+b)^2 := by nlinarith [mul_nonneg ha hb]
theorem massIdentification (hm : 0 < m) (hf : 0 < f)
    (he : m*f=2*e*g) : m=2*e*g/f := (eq_div_iff (ne_of_gt hf)).mpr he
theorem aliasCat (hp : 0 ≤ p) (hr : 0 ≤ r) (he : p^2=r^2) : p=r := by nlinarith
theorem catGap (hm : 0 < m) :
    (q+p)^2/(2*m)-(q-p)^2/(2*m)=2*p*q/m := by field_simp <;> ring
theorem fourthBreak : (q+p)^4-(q-p)^4=8*p*q*(p^2+q^2) := by ring
theorem splitEnergy : (p+q)^2+(p-q)^2=2*(p^2+q^2) := by ring
theorem mixedOscillator (hr : 0 < r) (h : 1 ≤ r*t) :
    1/r ≤ t := (div_le_iff₀ hr).mpr (by linarith)
theorem trkPair (hd : 0 < d) (hb : 0 < b) (hh : 0 < h) :
    (2*m*d*b*x/h^2)*((a*d/2)*(c/b))=a*m*d^2*c*x/h^2 := by
  field_simp <;> ring
theorem fiPair (hc : 0 < c) (hh : 0 < h) :
    (2*m*d*b*x/h^2)*((a*d/2)*(b/c))=a*m*d^2*(b^2/c)*x/h^2 := by
  field_simp <;> ring
-- Each support line follows from the analytic curvature argument.
theorem envelope (wt A B : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ wt i) (hn : ∑ i ∈ s, wt i = 1)
    (ha : ∑ i ∈ s, wt i * A i = r)
    (lo : ∀ i ∈ s, A i - 1 ≤ B i)
    (hi : ∀ i ∈ s, B i ≤ b + a*(A i-r)) :
    r-1 ≤ ∑ i ∈ s, wt i * B i ∧ (∑ i ∈ s, wt i * B i) ≤ b := by
  constructor
  · calc
      r-1 = ∑ i ∈ s, (wt i * A i - wt i) := by rw [sum_sub_distrib,ha,hn]
      _ ≤ ∑ i ∈ s, wt i * B i := by
        apply Finset.sum_le_sum
        intro i hi'
        have l := mul_le_mul_of_nonneg_left (lo i hi') (hw i hi')
        linarith
  · calc
      (∑ i ∈ s, wt i * B i) ≤ ∑ i ∈ s, (wt i * (b-a*r) + a*(wt i*A i)) := by
        apply Finset.sum_le_sum
        intro i hi'
        have h' := mul_le_mul_of_nonneg_left (hi i hi') (hw i hi')
        linarith
      _ = b := by rw [sum_add_distrib, ← sum_mul, ← mul_sum,ha,hn]; ring
theorem seriesCoeff (ha : 0 ≤ a) (hn : 2 ≤ x) : (1-x/2)*a ≤ 0 :=
  mul_nonpos_of_nonpos_of_nonneg (by linarith) ha
theorem trkRange (ht : 0 < t) (hs : t ≤ 1) (hy : 0 ≤ y) :
    y*t ≤ y/t := by
  apply (le_div_iff₀ ht).mpr
  nlinarith [mul_nonneg hy (show 0 ≤ 1-t^2 by nlinarith)]
theorem chordCost (hh : 0 < x) (hp : 0 ≤ p) (hd : p ≤ 1)
    (he : x=p*a+(1-p)*b) (hs : a ≤ b) : a ≤ x ∧ x ≤ b := by
  constructor <;> nlinarith
theorem energyCover (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a*b ≥ c^2) (ht : t*b = c) :
    0 ≤ a-2*t*c+t^2*b := by
  by_cases hz : b=0
  · rw [hz] at ht
    rw [← ht,hz]
    nlinarith
  · apply nonneg_of_mul_nonneg_right _ (lt_of_le_of_ne hb (Ne.symm hz))
    nlinarith [sq_nonneg (t*b-c)]

theorem dualDisk (h : x^2+y^2 ≤ 1) :
    (a*x+b*y)^2 ≤ a^2+b^2 := by
  nlinarith [sq_nonneg (a*y-b*x),mul_le_mul_of_nonneg_left h (show 0 ≤ a^2+b^2 by positivity)]
theorem scoreWitness (wt U V S L : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ wt i)
    (hu : ∑ i ∈ s, wt i * U i = v)
    (hs : ∑ i ∈ s, wt i * (S i * V i) = b*v)
    (hd : ∀ i ∈ s, (a*U i+S i*V i) ≤ L i) :
    (a+b)*v ≤ ∑ i ∈ s, wt i * L i := by
  calc
    (a+b)*v = ∑ i ∈ s, (a*(wt i*U i)+wt i*(S i*V i)) := by
      rw [sum_add_distrib, ← mul_sum,hu,hs]; ring
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      have h' := mul_le_mul_of_nonneg_left (hd i hi) (hw i hi)
      linarith
theorem harmonic (hr : 0 < r) (hc : 2*b ≤ 5*r)
    (hf : 0 ≤ 32*b+12*(-r)-2*r-12*(2*r)-18*t) : 3*t ≤ 7*r := by linarith
theorem harmonicMiss (hi : 3*t ≤ 7*r) : 2*r ≤ 3*(3*r-t) := by linarith
theorem reverse (hf : a+b ≤ 1) : a ≤ 1/2 ∨ b ≤ 1/2 := by
  by_cases h : a ≤ 1/2
  · exact Or.inl h
  · exact Or.inr (by linarith)
theorem conditionalGram (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : x^2 ≤ a*b) (hd : a ≤ t) (he : b ≤ t) : x ≤ t := by nlinarith
theorem pureScore (hv : v^2*b^2 ≤ 1-v^2) : (1+b^2)*v^2 ≤ 1 := by nlinarith
theorem independent (hx : x^2*(1+a) ≤ 1) (hy : y^2*(1+a) ≤ 1)
    (ha : 0 ≤ a) : (x*y)*(1+a) ≤ 1 := by
  nlinarith [mul_nonneg (sq_nonneg (x-y)) (show 0 ≤ 1+a by linarith)]
theorem tangent (ha : 0 < a) :
    2*x ≤ a+x^2/a := by
  have h : 2*x-a ≤ x^2/a := by
    apply (le_div_iff₀ ha).mpr
    nlinarith [sq_nonneg (x-a)]
  linarith
theorem sameBudget (hx : 0 < x) (ha : 0 < a) :
    (x+a)*(x+a)-4*x*a=(x-a)^2 := by ring
theorem signedTransfer (wt P H : ι → ℝ) :
    (∑ i ∈ s, wt i * (H i + v * P i)^2) +
    (∑ i ∈ s, wt i * (H i - v * P i)^2) -
    2 * (∑ i ∈ s, wt i * H i^2) =
    (2*v^2) * ∑ i ∈ s, wt i * P i^2 := by
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  ring
theorem echoWork (hm : 0 < m) :
    ((p+q)^2/(2*m)+(p-q)^2/(2*m))/2-p^2/(2*m)=q^2/(2*m) := by
  field_simp <;> ring
theorem oddBound (hc : c^2 ≤ a*b) :
    ((a+2*v*c+v^2*b)-(a-2*v*c+v^2*b))^2 ≤ 16*a*(v^2*b) := by
  nlinarith [mul_le_mul_of_nonneg_left hc (sq_nonneg v)]
theorem tensor (u v : ℝ) :
    (u*(a*x+b*y)+v*(b*x+c*y))^2 =
    (u*a+v*b)^2*x^2 + 2*(u*a+v*b)*(u*b+v*c)*x*y + (u*b+v*c)^2*y^2 := by ring
theorem echoReadout (hp : 0 < p) :
    ((a+v*b)^2/p+(a-v*b)^2/p)/2-a^2/p=v^2*(b^2/p) := by field_simp <;> ring
-- Exact normalized sector probabilities a,b. Homogeneous inequality, no division by zero.
theorem sectorLoss (ha : 0 ≤ a) (hb : 0 ≤ b) (hz : 0 < a+b) :
    (a+b)/2-2*a*b/(a+b)=(a-b)^2/(2*(a+b)) := by
  field_simp <;> ring
theorem reference (wt D X : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ wt i)
    (hn : ∑ i ∈ s, wt i * (D i)^2 = 1-f)
    (hx : ∑ i ∈ s, wt i * (X i)^2 = 4*v+1)
    (hc : ∑ i ∈ s, wt i * (D i * X i) = 1)
    (hv : 0 ≤ v) : (4*v+1)*f ≤ 4*v := by
  let t := 4*v+1
  have h : 0 ≤ ∑ i ∈ s, (t^2 * (wt i * (D i)^2) - (2*t) * (wt i * (D i * X i)) + wt i * (X i)^2) := by
    apply sum_nonneg
    intro i hi
    have hp := mul_nonneg (hw i hi) (sq_nonneg (t * D i-X i))
    linarith
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, hn,hx,hc] at h
  dsimp [t] at h
  apply le_of_mul_le_mul_left _ (show 0 < 4*v+1 by linarith)
  linarith
theorem binomialEquality (ht : 0 < a+b) (hn : 0 < v+1)
    (he : k*a=(v+1-k)*b) :
    (b-a)/(a+b)=(2*k-(v+1))/(v+1) := by
  field_simp
  linarith
end L498

#print axioms L498.transfer
#print axioms L498.boost
#print axioms L498.velocity
#print axioms L498.pureTransfer
#print axioms L498.kineticCap
#print axioms L498.massIdentification
#print axioms L498.aliasCat
#print axioms L498.catGap
#print axioms L498.fourthBreak
#print axioms L498.splitEnergy
#print axioms L498.mixedOscillator
#print axioms L498.trkPair
#print axioms L498.fiPair
#print axioms L498.envelope
#print axioms L498.seriesCoeff
#print axioms L498.trkRange
#print axioms L498.chordCost
#print axioms L498.energyCover
#print axioms L498.dualDisk
#print axioms L498.scoreWitness
#print axioms L498.harmonic
#print axioms L498.harmonicMiss
#print axioms L498.reverse
#print axioms L498.conditionalGram
#print axioms L498.pureScore
#print axioms L498.independent
#print axioms L498.tangent
#print axioms L498.sameBudget
#print axioms L498.signedTransfer
#print axioms L498.echoWork
#print axioms L498.oddBound
#print axioms L498.tensor
#print axioms L498.echoReadout
#print axioms L498.sectorLoss
#print axioms L498.reference
#print axioms L498.binomialEquality
