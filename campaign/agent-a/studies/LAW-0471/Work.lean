import Mathlib
namespace L471

-- Conditional on history, references, identity of first lab and its own input.
-- Columns 00,01,10,11 of the other two bits. First flag is 1 with probability p.
theorem first (p a b c d : ℝ) (hp : 0 ≤ p)
    (ha : a ≤ 1-p) (hb : b ≤ p) (hc : c ≤ 1-p) (hd : d ≤ 1-p) :
    (a+b+c+d)/4 ≤ 3/4 := by linarith

theorem average {ι : Type} (s : Finset ι) (w x : ι → ℝ) (b : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hs : ∑ i ∈ s, w i = 1)
    (hx : ∀ i ∈ s, x i ≤ b) : ∑ i ∈ s, w i * x i ≤ b := by
  calc
    _ ≤ ∑ i ∈ s, w i * b := Finset.sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (hx i hi) (hw i hi)
    _ = b := by rw [← Finset.sum_mul, hs, one_mul]

-- Three one-hot settings. Two require incompatible first outputs at input 0.
theorem three (p a b c : ℝ) (ha : a ≤ 1-p) (hb : b ≤ p) (hc : c ≤ 1) :
    a+b+c ≤ 2 := by linarith

theorem line (v : ℝ) (h : 3*((1+3*v)/4) ≤ 2) : v ≤ 5/9 := by linarith
theorem locked (v : ℝ) (h : (1+3*v)/4 ≤ 3/4) : v ≤ 2/3 := by linarith
theorem gap : (3:ℝ)/7 < 1/2 ∧ (1:ℝ)/2 < 5/9 ∧ (5:ℝ)/9 < 2/3 := by norm_num

-- Probabilities of four outputs, labeled none, A, B, C.
theorem marginal (v : ℝ) : (1+3*v)/4 + 3*((1-v)/4) = 1 := by ring
theorem uniform (v : ℝ) : ((1+3*v)/4 + 3*((1-v)/4))/4 = 1/4 := by ring
theorem absent (p q : ℝ) (h : p+q=1) : p/4+q/4=1/4 := by linarith

-- In a two-use extension clamp Z₁=0, Z₂=1. Feed X₁ and Y₂ from A₂ and B₁.
-- For each open input pair, let e and f be marginal error probabilities.
-- g = probability of two errors. Both feedback polarities have to normalize.
theorem disagreement (e f g : ℝ) (h : 0 ≤ g) : e+f-2*g ≤ e+f := by linarith
theorem loopMass (a b c d : ℝ) (h : a+b=1) (k : c+d=1) :
    (a+b+c+d)/4=1/2 := by linarith

theorem budget (v w g : ℝ) (hg : 0 ≤ g)
    (h : (1-v)/2+(1-w)/2-2*g=1/2) : v+w ≤ 1 := by linarith
theorem robust (v w g delta : ℝ) (hg : 0 ≤ g)
    (h : (1-v)/2+(1-w)/2-2*g ≥ (1-delta)/2) : v+w ≤ 1+delta := by linarith
theorem equal (v : ℝ) (h : v+v ≤ 1) : v ≤ 1/2 := by linarith
theorem productMass (v w : ℝ) :
    (1-v)/2+(1-w)/2-2*((1-v)/2*((1-w)/2))=(1-v*w)/2 := by ring
theorem productLimit (v w : ℝ) (h : (1-v*w)/2=1/2) : v=0 ∨ w=0 := by
  apply mul_eq_zero.mp
  linarith
theorem mixture (v w t : ℝ) :
    v*t+w*(1/4 : ℝ)+(1-v-w)*(1/4 : ℝ)=v*t+(1-v)/4 := by ring
theorem noDouble (v w : ℝ) (h : v+w ≤ 1) (hv : 5/9 < v) : w < 4/9 := by linarith
theorem noFixed (x : Bool) : x ≠ (!x) := by cases x <;> decide
theorem efficiency (s : ℝ) (h : (3/4:ℝ) < s^3) : 0 < s^3 := by linarith
theorem leakage (f : ℝ) : (1-f)*(3/4)+f=(3+f)/4 := by ring
end L471
#print axioms L471.first
#print axioms L471.average
#print axioms L471.three
#print axioms L471.line
#print axioms L471.locked
#print axioms L471.gap
#print axioms L471.marginal
#print axioms L471.uniform
#print axioms L471.absent
#print axioms L471.disagreement
#print axioms L471.loopMass
#print axioms L471.budget
#print axioms L471.robust
#print axioms L471.equal
#print axioms L471.productMass
#print axioms L471.productLimit
#print axioms L471.mixture
#print axioms L471.noDouble
#print axioms L471.noFixed
#print axioms L471.efficiency
#print axioms L471.leakage
