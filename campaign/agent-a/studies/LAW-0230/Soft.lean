import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
noncomputable section
namespace Soft
abbrev Data := List (ℝ × ℝ)
def R : Data → ℝ
| [] => 0
| (p,_)::xs => p + R xs
def M (q : ℝ) : Data → ℝ
| [] => 0
| (p,a)::xs => p*(1+a*q)+M q xs
def G (q : ℝ) : Data → ℝ
| [] => 0
| (p,a)::xs => p*(1+a*q)^2+G q xs
def row (a : ℝ) : Data → ℝ
| [] => 0
| (p,b)::xs => p*(a-b)^2 + row a xs
def pairs : Data → ℝ
| [] => 0
| (p,a)::xs => p*row a xs + pairs xs
theorem line (q a : ℝ) (xs : Data) :
    G q xs - 2*(1+a*q)*M q xs + (1+a*q)^2*R xs = q^2*row a xs := by
  induction xs with
  | nil => simp [G,M,R,row]
  | cons z xs ih =>
    rcases z with ⟨p,b⟩
    simp only [G,M,R,row]
    linear_combination ih
theorem variance (q : ℝ) (xs : Data) :
    R xs*G q xs - (M q xs)^2 = q^2*pairs xs := by
  induction xs with
  | nil => simp [G,M,R,pairs]
  | cons z xs ih =>
    rcases z with ⟨p,a⟩
    simp only [G,M,R,pairs]
    linear_combination ih + p * line q a xs
theorem rowpos (a : ℝ) (xs : Data) (h : ∀ z ∈ xs, 0≤z.1) : 0≤row a xs := by
  induction xs with
  | nil => simp [row]
  | cons z xs ih =>
    rcases z with ⟨p,b⟩
    simp only [List.forall_mem_cons] at h
    exact add_nonneg (mul_nonneg h.1 (sq_nonneg _)) (ih h.2)
theorem pairpos (xs : Data) (h : ∀ z ∈ xs, 0≤z.1) : 0≤pairs xs := by
  induction xs with
  | nil => simp [pairs]
  | cons z xs ih =>
    rcases z with ⟨p,b⟩
    simp only [List.forall_mem_cons] at h
    exact add_nonneg (mul_nonneg h.1 (rowpos _ xs h.2)) (ih h.2)
theorem unobserved (q d : ℝ) (xs : Data) :
    R xs*(G q xs+d)-(M q xs)^2=q^2*pairs xs+R xs*d := by
  linear_combination variance q xs
theorem soft (xs : Data) : R xs * G 0 xs = (M 0 xs)^2 := by
  apply sub_eq_zero.mp
  simpa using variance 0 xs
theorem hidden (xs : Data) (d : ℝ) (h : 0<d) (r : 0<R xs) :
    (M 0 xs)^2 < R xs*(G 0 xs+d) := by
  rw [← soft]
  nlinarith [mul_pos h r]
theorem ward (a b dp : ℝ) (hp : dp ≠ 0) (w : a*dp+b*(-dp)=0) : a=b := by
  apply mul_right_cancel₀ hp
  linarith
theorem projection (k mass contraction tr : ℝ) (div : contraction=0) (tt : tr=0) :
    k*(contraction-mass*tr)=0 := by simp [div,tt]
#print axioms line
#print axioms variance
#print axioms rowpos
#print axioms pairpos
#print axioms unobserved
#print axioms soft
#print axioms hidden
#print axioms ward
#print axioms projection
end Soft
