import Mathlib
namespace L481

theorem subtract (p : ℝ) : (1-p)^2+2*p*(1-p)+p^2=1 := by ring

theorem tail (a r : ℝ) (ha : a ≤ 1) (hr : |r| ≤ (1-a)^2) :
    |(a^2 + r) - (2*a-1)| ≤ 2*(1-a)^2 := by
  have h := abs_le.mp hr
  apply abs_le.mpr
  constructor <;> nlinarith [sq_nonneg (1-a)]

theorem occurs (x y : ℝ) (hy : 0 ≤ y) (h : x + y ≤ 1) :
    y^2 ≤ (1-x)^2 := by nlinarith

theorem triple (v : ℝ) : (v^3)^2 = (v^2)^3 := by ring

theorem hidden (q : ℝ) :
    q^3+(1-q)^3 = (3*(q^2+(1-q)^2)-1)/2 := by ring

theorem gap (v : ℝ) :
    v^3 - (3*v^2-1)/2 = (1-v)^2*(2*v+1)/2 := by ring

theorem disjoint (p : ℝ) (h0 : 0 < p) (h1 : p < 1) :
    p*p < 1 := by nlinarith

theorem separator (c : ℝ) (hc : c < 1) : (1-c)/(1-c) = 1 :=
  div_self (by linarith)

theorem killed (c : ℝ) : (c-c)/(1-c) = 0 := by simp

theorem entropy (v l b s : ℝ) (hl : 0 < l)
    (lo : (1-v)*l ≤ s) (hi : s ≤ b) :
    1-b/l ≤ v := by
  have h : 1-v ≤ b/l := (le_div_iff₀ hl).mpr (le_trans lo hi)
  linarith

theorem bounded (v b : ℝ) (hv : v ≤ 1)
    (h : ∀ l : ℝ, 0 < l → (1-v)*l ≤ b) : v = 1 := by
  by_contra hn
  have hp : 0 < 1-v := sub_pos.mpr (lt_of_le_of_ne hv hn)
  have h0 := h 1 (by norm_num)
  have hp' : 0 < b+1 := by linarith
  have h1 := h ((b+1)/(1-v)) (div_pos hp' hp)
  rw [mul_div_cancel₀ _ hp.ne'] at h1
  linarith

theorem pair (a b : ℝ) :
    a^2+b^2+2*(-1)*a*b=(a-b)^2 := by ring

theorem duplicate (a : ℝ) : a^2+a^2+2*(-1)*a*a=0 := by ring

theorem lift (p A z s y : ℝ) (ha : A ≤ 1) (hp : 0 ≤ p)
    (obs : y ≤ A*p+z*s) : y-z*s ≤ p := by nlinarith

theorem tritter (p t : ℝ) :
    3*((1-3*p+2*t)/27)=(1-3*p+2*t)/9 := by ring

theorem transfer (p c : ℝ) (hc : 0 < c) (hp : p ≤ c) :
    (p/c)*c = p ∧ p/c ≤ 1 := by
  exact ⟨div_mul_cancel₀ _ hc.ne', (div_le_one hc).mpr hp⟩
end L481

#print axioms L481.subtract
#print axioms L481.tail
#print axioms L481.occurs
#print axioms L481.triple
#print axioms L481.hidden
#print axioms L481.gap
#print axioms L481.disjoint
#print axioms L481.separator
#print axioms L481.killed
#print axioms L481.entropy
#print axioms L481.bounded
#print axioms L481.pair
#print axioms L481.duplicate
#print axioms L481.lift
#print axioms L481.tritter
#print axioms L481.transfer

namespace L481
-- Split complex amplitudes into real and imaginary parts.
theorem gram {I K : Type} [Fintype I] [Fintype K]
    (u : I → K → ℝ) (a : I → ℝ) :
    (∑ i, ∑ j, a i * a j * ∑ k, u i k * u j k) =
    ∑ k, (∑ i, a i * u i k)^2 := by
  simp only [Finset.mul_sum, pow_two, Finset.sum_mul]
  have aux (i : I) :
      (∑ j, ∑ k, a i * a j * (u i k * u j k)) =
      ∑ k, ∑ j, a i * a j * (u i k * u j k) := Finset.sum_comm
  simp_rw [aux]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro k _
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem positive {I K : Type} [Fintype I] [Fintype K]
    (u : I → K → ℝ) (a b : I → ℝ) :
    0 ≤ (∑ i, ∑ j, a i * a j * ∑ k, u i k * u j k)
      + (∑ i, ∑ j, b i * b j * ∑ k, u i k * u j k) := by
  rw [gram u a, gram u b]
  exact add_nonneg (Finset.sum_nonneg fun _ _ => sq_nonneg _)
    (Finset.sum_nonneg fun _ _ => sq_nonneg _)

theorem window (p L : ℝ) (h : p = 1) (hL : 0 < L) :
    ¬ L/10 ≤ (1-p)/2 := by linarith
end L481
#print axioms L481.gram
#print axioms L481.positive
#print axioms L481.window
