import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RadialEdge

-- Differentiating y₁ y₂' − y₁' y₂ in physical time.
theorem localIdentity (v l r x y dx dy ddx ddy : ℝ)
    (hx : ddx= -(v+l)*x) (hy : ddy= -(v+r)*y) :
    dx*dy + x*ddy - (ddx*y + dx*dy) = -(r-l)*(x*y) := by
  rw [hx,hy]
  ring

theorem falling (l r x y dx dy I : ℝ)
    (lt : l<r) (p : 0<I) (neg : x<0) (neg' : y<0)
    (wr : x*dy-dx*y= -(r-l)*I) :
    dy/y < dx/x := by
  rw [← neg_div_neg_eq dy y, ← neg_div_neg_eq dx x, div_lt_div_iff₀ (neg_pos.mpr neg') (neg_pos.mpr neg)]
  linarith only [wr, mul_pos (sub_pos.mpr lt) p]

theorem rising (l r x y dx dy I : ℝ)
    (lt : l<r) (p : 0<I) (neg : dx<0) (neg' : dy<0)
    (wr : x*dy-dx*y= -(r-l)*I) :
    x/dx < y/dy := by
  rw [← neg_div_neg_eq x dx, ← neg_div_neg_eq y dy, div_lt_div_iff₀ (neg_pos.mpr neg) (neg_pos.mpr neg')]
  linarith only [wr, mul_pos (sub_pos.mpr lt) p]

-- A common small-step window suffices on a compact parameter interval.
theorem chain (f : ℝ → ℝ) (L R δ : ℝ) (lr : L<R) (pos : 0<δ)
    (step : ∀ x y, L≤x → x<y → y≤R → y-x<δ → f x<f y) :
    f L < f R := by
  obtain ⟨n,hn⟩ := exists_nat_gt ((R-L)/δ)
  have hn0 : (0:ℝ) < n := lt_trans (div_pos (sub_pos.mpr lr) pos) hn
  let s := (R-L)/(n:ℝ)
  have hs : 0<s := div_pos (sub_pos.mpr lr) hn0
  have ne : (n:ℝ)*s=R-L := mul_div_cancel₀ _ hn0.ne'
  have small : s<δ := by
    apply (div_lt_iff₀ hn0).mpr
    rw [mul_comm]
    exact (div_lt_iff₀ pos).mp hn
  have last : L+(n:ℝ)*s = R := by linarith
  have aux : ∀ j : ℕ, 0<j → j≤n → f L < f (L+(j:ℝ)*s) := by
    intro j
    induction j with
    | zero => intro h; exact False.elim (Nat.not_lt_zero _ h)
    | succ j ih =>
      intro _ hle
      have up : ((j+1:ℕ):ℝ) ≤ n := Nat.cast_le.mpr hle
      have h1 : (0:ℝ) ≤ j := Nat.cast_nonneg _
      have st := step (L+(j:ℝ)*s) (L+((j+1:ℕ):ℝ)*s)
        (le_add_of_nonneg_right (mul_nonneg h1 hs.le))
        (by rw [Nat.cast_succ]; linarith)
        (le_trans (add_le_add_left (mul_le_mul_of_nonneg_right up hs.le) _) last.le)
        (by rw [Nat.cast_succ]; linarith)
      by_cases t : j=0
      · simpa [t] using st
      · exact lt_trans (ih (Nat.pos_of_ne_zero t) (Nat.le_of_succ_le hle)) st
  have fin := aux n (Nat.cast_pos.mp hn0) le_rfl
  rw [last] at fin
  exact fin

end RadialEdge
#print axioms RadialEdge.localIdentity
#print axioms RadialEdge.falling
#print axioms RadialEdge.rising
#print axioms RadialEdge.chain
