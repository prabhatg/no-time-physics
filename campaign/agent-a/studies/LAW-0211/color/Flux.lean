import Std
namespace Flux
-- If an integral endpoint flow is nonzero mod 3, a boundary edge is active.
theorem triality (n e : Nat) (h : n%3 ≠ 0) (count : n ≤ 2*e) : 0 < e := by
  omega
-- Counting disjoint shells, including the zero-length null.
theorem shells (ns : List Nat) (h : ∀ n ∈ ns, 0 < n) : ns.length ≤ ns.sum := by
  induction ns with
  | nil => simp
  | cons u vs ih =>
    have a := h u (by simp)
    have b := ih (by intro v hv; exact h v (by simp [hv]))
    simp
    omega
-- A signed compensation by a single lepton when both endpoint moves are small.
theorem reservoir (a b : Int) (ha : -2 ≤ a ∧ a ≤ 2) (hb : -2 ≤ b ∧ b ≤ 2)
    (hz : (a+b)%3=0) : a+b=0 ∨ a+b=3 ∨ a+b= -3 := by omega
-- Neutral spin flip obeys residual identity at excitation e.
theorem mixed (x y w e k : Int) (hx : x ≠ 0) (hr : e ≠ 2*k)
    (h : (e-2*k)*x=w*y) : y ≠ 0 := by
  have a : e-2*k ≠ 0 := by omega
  have b := Int.mul_ne_zero a hx
  intro hy
  simp [hy] at h
  exact b h
theorem bounds (vac pair lo hi : Int) (a : pair ≤ vac+hi) (b : vac ≤ pair+lo) :
    -lo ≤ pair-vac ∧ pair-vac ≤ hi := by omega
-- A nilpotent rescaled reduction cannot have fixed nonzero vectors.
theorem iterate {X : Type} (A : X → X) (v z : X)
    (step : A v = v) (zero : Nat.repeat A 13 v = z) : v=z := by
  have h (n : Nat) : Nat.repeat A n v = v := by
    induction n with
    | zero => rfl
    | succ n ih => simp [Nat.repeat, ih, step]
  exact (h 13).symm.trans zero
#print axioms triality
#print axioms shells
#print axioms reservoir
#print axioms mixed
#print axioms bounds
#print axioms iterate
end Flux
