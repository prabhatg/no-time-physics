import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace Boost

-- An entry of the residual with at most quadratic increments is constant.
theorem small_increments (f : ℝ → ℝ) (C : ℝ)
    (bd : ∀ x y, |f y-f x| ≤ C*(y-x)^2) (x y : ℝ) : f y=f x := by
  have step : ∀ n : ℕ, ∀ a b, (n+1:ℝ)*|f b-f a| ≤ C*(b-a)^2 := by
    intro n
    induction n with
    | zero => simpa using bd
    | succ n ih =>
      intro a b
      let m := (a+b)/2
      have h1 := ih a m
      have h2 := ih m b
      have tr := abs_sub_le (f b) (f m) (f a)
      have hp := mul_le_mul_of_nonneg_left tr (by positivity : 0 ≤ (n:ℝ)+1)
      have aux : C*(m-a)^2+C*(b-m)^2=C*(b-a)^2/2 := by dsimp [m]; ring
      rw [Nat.cast_succ]
      have ho := mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (abs_nonneg (f b-f a))
      linarith
  by_contra ne
  have h : 0 < |f y-f x| := abs_pos.mpr (sub_ne_zero.mpr ne)
  obtain ⟨n,hn⟩ := exists_nat_gt (C*(y-x)^2 / |f y-f x|)
  have := (div_lt_iff₀ h).mp hn
  linarith [step n x y]

-- F is a real or imaginary entry of H² along any momentum line.
-- The midpoint boost fixes the linear Taylor coefficient 2(a+bx).
theorem sourced_square (F : ℝ → ℝ) (a b C : ℝ)
    (ward : ∀ x y, |F y-F x-2*(a+b*x)*(y-x)| ≤ C*(y-x)^2)
    (k : ℝ) : F k=F 0+2*a*k+b*k^2 := by
  let f := fun z => F z-2*a*z-b*z^2
  have bd : ∀ x y, |f y-f x| ≤ (C+|b|)*(y-x)^2 := by
    intro x y
    rw [show f y-f x=(F y-F x-2*(a+b*x)*(y-x))-b*(y-x)^2 by dsimp [f]; ring]
    apply le_trans (abs_sub _ _)
    rw [abs_mul, abs_of_nonneg (sq_nonneg (y-x)), add_mul]
    exact add_le_add_right (ward x y) _
  have h := small_increments f (C+|b|) bd 0 k
  dsimp [f] at h
  linarith

theorem square_root {ι : Type} (F : ι → ι → ℝ → ℝ) (c2 : ℝ) (d : ι → ι → ℝ)
    (ward : ∀ i j, ∃ C : ℝ, 0 ≤ C ∧ ∀ x y,
      |F i j y-F i j x-2*(c2*d i j*x)*(y-x)| ≤ C*(y-x)^2)
    (i j : ι) (k : ℝ) : F i j k - c2*d i j*k^2=F i j 0 := by
  obtain ⟨C,_,b⟩ := ward i j
  have s := sourced_square (F i j) 0 (c2*d i j) C (by simpa using b) k
  linarith

theorem clock (D D' t c p : ℝ) (hc : 0<c) (hp : p≠0)
    (motion : D'-D=t*c^2*p) : (D'-D)*p/(c^2*p^2)=t := by
  rw [motion]
  field_simp
  ring

theorem generator (a b u v w : ℝ) :
    (a*v-b*u)*w = a*(v*w)-b*(u*w) := by ring

theorem deformation (a b c d x y : ℝ) :
    (a*b-c*d)*(x+y)/2=(a*b*((x+y)/2)-c*d*((x+y)/2)) := by ring

end Boost
#print axioms Boost.small_increments
#print axioms Boost.sourced_square
#print axioms Boost.square_root
#print axioms Boost.clock
#print axioms Boost.generator
#print axioms Boost.deformation
