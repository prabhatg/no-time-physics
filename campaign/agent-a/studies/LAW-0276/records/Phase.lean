import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Phase
-- A and B are Rayleigh quotients of the mass and gradient matrices.
def Bottom {ι : Type} (A B : ι → ℝ) (q x : ℝ) : Prop :=
  (∀ i, x ≤ A i + q * B i) ∧ (∃ i, x = A i + q * B i)

theorem clock {ι : Type} (A B : ι → ℝ) (cap : ∀ i, B i ≤ 1)
    (u v w : ℝ) (g : Bottom A B 0 u)
    (f : Bottom A B 4 v) (s : Bottom A B 16 w) :
    v - 4 ≤ u ∧ u ≤ (4*v-w)/3 := by
  obtain ⟨i, hi⟩ := g.2
  obtain ⟨j, hj⟩ := f.2
  constructor
  · linarith [cap i, f.1 i]
  · linarith [g.1 j, s.1 j]

theorem saturated {ι : Type} (A B : ι → ℝ) (cap : ∀ i, B i ≤ 1)
    (u v w : ℝ) (g : Bottom A B 0 u) (f : Bottom A B 4 v)
    (s : Bottom A B 16 w) (h : w-v=12) (i : ι) (hi : A i = u) :
    B i = 1 ∧ (∀ q : ℝ, 0 ≤ q → q ≤ 16 → Bottom A B q (u+q)) := by
  have k := clock A B cap u v w g f s
  have bi : B i = 1 := by linarith [cap i, f.1 i]
  refine ⟨bi, ?_⟩
  intro q _ hq
  constructor
  · intro j
    have hp := mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr (cap j))
    nlinarith [s.1 j]
  · exact ⟨i, by rw [hi,bi,mul_one]⟩

theorem gate (L T c : ℝ) (gate : 2*L=c*T) (h : c=1) :
    L=T/2 := by rw [h] at gate; linarith
theorem timeWrap (n : ℝ) : 17/4*(1+4*n) - 17/4 = 17*n := by ring
end Phase
#print axioms Phase.clock
#print axioms Phase.saturated
#print axioms Phase.gate
#print axioms Phase.timeWrap
