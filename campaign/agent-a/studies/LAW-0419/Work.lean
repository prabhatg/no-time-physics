import Mathlib
namespace L419

-- Readout plus return of a degenerate ternary pointer, any incoming marks.
theorem tritReturn (m b : ZMod 3) : b + m - m = b ∧ 0 + m = m := by
  exact ⟨add_sub_cancel_right _ _, zero_add _⟩

theorem fullRange (a b c : ℝ) (ha : -1 ≤ a) (hc : c ≤ 1)
    (h : c - a = 2) (hs : a+b+c = 0) :
    a = -1 ∧ b = 0 ∧ c = 1 ∧ (a^2+b^2+c^2)/3 = 2/3 := by
  have h1 : a = -1 := by linarith
  have h2 : b = 0 := by linarith
  have h3 : c = 1 := by linarith
  exact ⟨h1,h2,h3,by rw [h1,h2,h3]; norm_num⟩

theorem sameCount (r g : ℝ) :
    r*((-g)^2+0^2+g^2)/3 = g^2*(2*r/3) := by ring

-- Standard bath identity as a premise. Entropies in nats, heat positive into bath.
theorem erase (Q kT s i d : ℝ) (hk : 0 ≤ kT) (hi : 0 ≤ i) (hd : 0 ≤ d)
    (balance : Q=kT*(s+i+d)) : kT*s ≤ Q := by
  rw [balance]
  exact mul_le_mul_of_nonneg_left (by linarith) hk

theorem capacity (lost stored issued cap : ℝ)
    (h : issued ≤ lost + stored) (hcap : stored ≤ cap) :
    issued - cap ≤ lost := by linarith

theorem passiveReturn (e p : ℝ) : (e+p)-p-e = 0 := by ring

theorem laplaceSign (left right smooth : ℝ)
    (h : left < 0) (g : 0 < right) (hs : 0 < smooth) :
    left * right * smooth < 0 :=
  mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos h g) hs

theorem workFloor {ι : Type} [Fintype ι] (w y a : ι → ℝ) (lag : ℝ)
    (hw : ∀ j, 0 ≤ w j) (hs : ∀ j, |y j| ≤ lag * a j) :
    |∑ j, w j * y j| ≤ lag * ∑ j, w j * a j := by
  calc
    _ ≤ ∑ j, |w j * y j| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j, lag * (w j * a j) := by
      apply Finset.sum_le_sum
      intro j _
      rw [abs_mul, abs_of_nonneg (hw j)]
      exact (mul_le_mul_of_nonneg_left (hs j) (hw j)).trans_eq (by ring)
    _ = _ := (Finset.mul_sum _ _ _).symm

theorem locality (r remote V W rho : ℝ)
    (h : (r-remote)^2 ≤ 8*W*V*(1-rho)) (hz : remote=0) (he : rho=1) :
    r=0 := by
  rw [hz,he] at h
  nlinarith [sq_nonneg r]

theorem triangleWeight (x : ℝ) (h : 0 < x) :
    0 < (x - Real.sin x)/x^2 := by
  exact div_pos (sub_pos.mpr (Real.sin_lt h)) (by positivity)

theorem hiddenBand (signal missed observed : ℝ)
    (hc : signal + missed = 0) (hb : |missed| ≤ observed) :
    signal ≤ observed := by
  have h := (abs_le.mp hb).1
  linarith

theorem equalPaidLaw (em fixed : ℝ) (h : em=fixed) (hf : fixed ≠ 0) :
    em/fixed=1 := by rw [h]; exact div_self hf

end L419
#print axioms L419.tritReturn
#print axioms L419.fullRange
#print axioms L419.sameCount
#print axioms L419.erase
#print axioms L419.capacity
#print axioms L419.passiveReturn
#print axioms L419.laplaceSign
#print axioms L419.workFloor
#print axioms L419.locality
#print axioms L419.triangleWeight
#print axioms L419.hiddenBand
#print axioms L419.equalPaidLaw
