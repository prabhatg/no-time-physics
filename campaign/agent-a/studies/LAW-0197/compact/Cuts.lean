import Std
namespace Cuts197

-- A divergence equation on a slab gives the same unit outward net
-- Fourier index through every shell between source and conductor.
theorem gauss (flux : Nat → Int) (source : flux 0 = 1)
    (empty : ∀ i, flux (i+1) - flux i = 0)
    (r : Nat) : flux r = 1 := by
  induction r with
  | zero => assumption
  | succ i ih => have := empty i; omega

theorem chargedEdge (edges : List Int) (h : edges.sum = 1) :
    ∃ a ∈ edges, 1 ≤ a := by
  apply Classical.byContradiction
  intro hu
  have f : ∀ x ∈ edges, x ≤ 0 := by
    intro x hx
    apply Classical.byContradiction
    intro h'
    exact hu ⟨x,hx,by omega⟩
  suffices s : edges.sum ≤ 0 by omega
  clear hu h
  induction edges with
  | nil => simp
  | cons x xs ih =>
    have a := f x (by simp)
    have b := ih (fun y hy => f y (by simp [hy]))
    simp only [List.sum_cons]
    omega

-- Two distinct even cuts cannot share a route of sup-diameter at most two.
theorem separated (r s a b : Int) (h : r < s) (u : a ≤ 2*r)
    (v : 2*s+1 ≤ b) : 2 < b-a := by omega

-- Column maxima M_j of G* Q. A nonnegative matrix A with row bounds
-- c gives (Av)_i ≤ c m whenever each v_j ≤ m.
theorem columnBound (weights : List Nat) (f : Nat → Nat) (m : Nat)
    (le : ∀ i, f i ≤ m) :
    (weights.map (fun i => i*f i)).sum ≤ weights.sum*m := by
  induction weights with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left _ (le x)) ih

theorem powers (a : Nat → Nat) (m c : Nat) (start : a 0 ≤ m)
    (step : ∀ n, a (n+1) ≤ c * a n) (n : Nat) : a n ≤ c^n*m := by
  induction n with
  | zero => simpa
  | succ n ih =>
    rw [Nat.pow_succ, Nat.mul_comm (c^n), Nat.mul_assoc]
    exact Nat.le_trans (step n) (Nat.mul_le_mul_left c ih)

-- A flow into the wall decomposes by deleting a positive path with
-- the smallest residual edge weight. Each step spends ≥1 occupied edge.
theorem sparsify (s : Nat → Nat)
    (step : ∀ n, 0 < s n → s (n+1) < s n)
    (stop : ∀ n, s n = 0 → s (n+1) = 0) : s (s 0) = 0 := by
  suffices h : ∀ n, s n ≤ s 0 - n by
    have := h (s 0)
    omega
  intro n
  induction n with
  | zero => simp
  | succ i ih =>
    by_cases z : s i = 0
    · rw [stop i z]
      omega
    · have := step i (by omega)
      omega

theorem sumApp (s t : List Int) : (s++t).sum = s.sum + t.sum := by
  induction s with
  | nil => simp
  | cons a s ih => simp [ih,Int.add_assoc]

-- Summable squared mean flow in units with a common denominator.
theorem meanCost (e t : Nat → Int) (s : Nat)
    (step : ∀ n, e n ≤ t n - t (n+1)) :
    ((List.range s).map e).sum ≤ t 0 - t s := by
  induction s with
  | zero => simp
  | succ i ih =>
    rw [List.range_succ,List.map_append,sumApp]
    have := step i
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil]
    omega

-- If the moment-matched discrete measure kills P², a strictly
-- positive discrepancy at the leading moment must remain.
theorem signal (uq dq u d tail : Int) (h : 0 < uq)
    (z : dq = 0) (a : uq = u + tail)
    (b : dq = d + tail) : d < u := by omega
#print axioms gauss
#print axioms chargedEdge
#print axioms separated
#print axioms columnBound
#print axioms powers
#print axioms sparsify
#print axioms meanCost
#print axioms signal
end Cuts197
