import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

import Mathlib.Tactic.LinearCombination
namespace L
noncomputable section
open Finset
variable (a b c d x y z t p u v w g s r : ℝ)
def fac (n : ℕ) : ℝ := n.factorial
theorem fpos (n : ℕ) : 0 < fac n := by
  unfold fac
  exact_mod_cast Nat.factorial_pos n

def mark (x : ℝ) (n : ℕ) :=
  ∑ k ∈ range (n+1), (-x)^k * (n.descFactorial k : ℝ) / (fac k * fac (k+1))
def productCoeff (a b : ℕ → ℝ) (n : ℕ) :=
  ∑ k ∈ range (n+1), a k * b (n-k)
theorem factorialIdentity (n k : ℕ) (h : k ≤ n) :
    (n.descFactorial k : ℝ) * fac (n-k) = fac n := by
  unfold fac
  exact_mod_cast (by rw [mul_comm, Nat.factorial_mul_descFactorial h] :
    n.descFactorial k * (n-k).factorial = n.factorial)

-- Equality in each coefficient of the formal exponential generating function.
theorem generating (n : ℕ) : mark x n / fac n =
    productCoeff (fun k => (-x)^k / (fac k * fac (k+1))) (fun j => 1/fac j) n := by
  unfold mark productCoeff
  rw [div_eq_mul_inv, Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro k hk
  have id := factorialIdentity n k (Nat.le_of_lt_succ (Finset.mem_range.mp hk))
  have hn := fpos n
  have hk1 := fpos k
  have hk2 := fpos (k+1)
  have hu := fpos (n-k)
  field_simp
  rw [← id]
  ring

-- Directional consequence of rotational invariance and a half-speed boost.
theorem noFrame (rot : 2*p=1) (boost : 4*p=3) : False := by linarith
theorem cap (h : 0 < v) (e : p=(1+v)/2) : 1/2 < p := by linarith
theorem shells (h : 0 < p) (hs : 0 < s) (e : x*p*s^2=u) :
    x ≤ 1/1000000 ↔ 1000000*u ≤ p*s^2 := by
  have k : 0 < p*s^2 := by positivity
  rw [← e];constructor
  · intro a; nlinarith [mul_le_mul_of_nonneg_right a k.le]
  · intro a; by_contra! b; nlinarith [mul_lt_mul_of_pos_right b k]

theorem commutator : c*x*y + y*(z-c*x) = y*z := by ring
theorem lossless (h : s^2=1-c^2) :
    (c*x+y)^2*s^2+(-s^2*x+c*y)^2=s^2*x^2+y^2 := by rw [h];ring
theorem area (h : s^2=1-c^2) : c*c-1*(-s^2)=1 := by nlinarith
theorem ground (h : x*y-z^2 ≥ 1/4) :
    (x*s^2+y)^2 ≥ s^2+(2*s*z)^2 := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg s),sq_nonneg (x*s^2-y)]
theorem equalityCase (h : x*y-z^2 ≥ 1/4) (hs : 0 < s) (e : x*s^2+y=s) :
    z=0 ∧ 2*s*x=1 := by
  have u := ground x y z s h
  rw [e] at u
  have w : 2*s*z=0 := by nlinarith [sq_nonneg (2*s*z)]
  have g : z=0 := (mul_eq_zero.mp w).resolve_left (by positivity)
  subst z
  have q : x*s^2=y := by
    nlinarith [sq_nonneg (x*s^2-y),mul_le_mul_of_nonneg_left h (sq_nonneg s),
      congrArg (fun w : ℝ => w^2) e]
  refine ⟨rfl, mul_right_cancel₀ hs.ne' ?_⟩
  nlinarith

theorem shear : a*(2-a*b)*b-(a*b-1)*(1-a*b)=1 := by ring
theorem prep (h : a*b=1) : a*(2-a*b)=a ∧ a*b-1=0 := by rw [h];constructor <;> ring
theorem g3 : 2*c*(2*c*b)-b=(4*c^2-1)*b := by ring
theorem defect :
    x*a^2+(1-x)*b^2-(x*a+(1-x)*b)^2=x*(1-x)*(a-b)^2 := by ring
theorem hidden (h : 0 < x) (k : x < 1) (e : a ≠ b) :
    x*a^2+(1-x)*b^2-(x*a+(1-x)*b)^2 > 0 := by
  rw [defect]; exact mul_pos (mul_pos h (by linarith)) (sq_pos_of_ne_zero (sub_ne_zero.mpr e))
theorem curved : (1/2:ℝ) -1/6=1/3 := by norm_num
theorem identify (h : x ≠ y) (k : a*x+6*b=c*x+6*d) (l : a*y+6*b=c*y+6*d) :
    a=c ∧ b=d := by
  have q : (x-y)*(a-c)=0 := by linarith
  have r := sub_eq_zero.mp ((mul_eq_zero.mp q).resolve_left (sub_ne_zero.mpr h))
  subst c
  exact ⟨rfl, by linarith⟩
theorem charge (h : a ≠ 0) (e : x*a=a*y) : x=y := by
  apply mul_right_cancel₀ h
  rw [e,mul_comm]
theorem aliasPair : (1/2:ℝ)*(3/4)+(5/2)*(1/4)=1/2+1*(1/2) := by norm_num
theorem blind (h : x=(1-6/6)*y) : x=0 := by rw [h];ring
theorem thermal (h : 0 < t) : (1+t)^2>1 := by nlinarith
theorem clock (h : 0 < p) (e : p*x=p*y) : x=y := mul_left_cancel₀ h.ne' e
theorem aberration (h : -1 ≤ x) (l : v < 1) (k : 0 < v) :
    0 < (x+v)/(1+v*x) ↔ -v < x := by
  have m : 0 < 1+v*x := by nlinarith
  rw [lt_div_iff₀ m]; constructor <;> intro hw <;> linarith
theorem noInvariantDirection (aProb : ℝ → ℝ) (k : 0 < v) (h : v < 1) (l : ∀ u : ℝ, -1 < u → u < 1 → aProb u = (1-u)/2) (e : aProb 0 = aProb (-v)) : False := by
  rw [l 0 (by norm_num) (by norm_num), l (-v) (by linarith) (by linarith)] at e
  linarith
end
end L
#print axioms L.fpos
#print axioms L.factorialIdentity
#print axioms L.generating
#print axioms L.noFrame
#print axioms L.cap
#print axioms L.shells
#print axioms L.commutator
#print axioms L.lossless
#print axioms L.area
#print axioms L.ground
#print axioms L.equalityCase
#print axioms L.shear
#print axioms L.prep
#print axioms L.g3
#print axioms L.defect
#print axioms L.hidden
#print axioms L.curved
#print axioms L.identify
#print axioms L.charge
#print axioms L.aliasPair
#print axioms L.blind
#print axioms L.thermal
#print axioms L.clock
#print axioms L.aberration
#print axioms L.noInvariantDirection
