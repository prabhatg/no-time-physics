import Mathlib.Tactic.Module
import Mathlib.Data.Matrix.ConjTranspose
import Mathlib.Data.Matrix.Notation
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
open Matrix Complex
namespace Walk
set_option maxHeartbeats 2000000

-- Product of the three nearest conditional shifts in spin coordinates.
theorem xyz (a b c x y z : ℝ) (hx : a^2+x^2=1)
    (hy : b^2+y^2=1) (hz : c^2+z^2=1) :
    (a*b*c-x*y*z)^2+(x*b*c+a*y*z)^2+(a*y*c-x*b*z)^2+(a*b*z+x*y*c)^2=1 := by
  calc
    _ = (a^2+x^2)*(b^2+y^2)*(c^2+z^2) := by ring
    _ = 1 := by rw [hx,hy,hz]; ring

theorem disp (a x y z m n : ℝ) (h : a^2+x^2+y^2+z^2=1)
    (coin : n^2+m^2=1) :
    (n*a)^2+((n*x)^2+(n*y)^2+(n*z)^2+m^2)=1 := by
  linear_combination n^2*h + coin

abbrev Op := Matrix (Fin 4) (Fin 4) ℂ
def cliff (x y z m : ℝ) : Op :=
  !![z, x-I*y, m, 0;
     x+I*y, -z, 0, m;
     m, 0, -z, -x+I*y;
     0, m, -x-I*y, z]

theorem hermitian (x y z m : ℝ) : (cliff x y z m)ᴴ = cliff x y z m := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [cliff, Matrix.conjTranspose_apply, Complex.star_def, sub_eq_add_neg]

theorem square (x y z m : ℝ) :
    cliff x y z m * cliff x y z m =
      ((x:ℂ)^2+(y:ℂ)^2+(z:ℂ)^2+(m:ℂ)^2) • (1:Op) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [cliff, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply] <;>
    ring_nf <;> simp [Complex.I_sq] <;> ring

def step (D : Op) (a : ℝ) : Op := (a:ℂ) • (1:Op) - I • D

theorem inverse (D : Op) (a d : ℝ) (hd : Dᴴ = D)
    (hs : D*D=(d:ℂ) • (1:Op)) (h : a^2+d=1) :
    (step D a)ᴴ * step D a = 1 := by
  have hh : (a:ℂ)*(a:ℂ)+(d:ℂ)=1 := by
    rw [← sq]
    exact_mod_cast h
  simp [step, hd, Complex.star_def, sub_mul, mul_sub, add_mul, mul_add, Matrix.smul_mul,
    Matrix.mul_smul, smul_smul, hs]
  rw [← mul_assoc I I, I_mul_I, mul_comm I (a:ℂ), neg_one_mul, neg_smul]
  rw [add_comm, add_sub_add_left_eq_sub]; simp [← add_smul, hh]

-- Quadratic characteristic relation.
theorem polynomial (D : Op) (a d : ℝ)
    (hs : D*D=(d:ℂ) • (1:Op)) (h : a^2+d=1) :
    step D a * step D a + 1 = (2*(a:ℂ)) • step D a := by
  have hh : (a:ℂ)*(a:ℂ)+(d:ℂ)=1 := by
    rw [← sq]
    exact_mod_cast h
  have aux : I*(I*(d:ℂ)) = -(d:ℂ) := by rw [← mul_assoc, I_mul_I, neg_one_mul]
  calc
    _ = (2*(a:ℂ)) • step D a + (1-(a:ℂ)*a-d) • (1:Op) := by
      simp only [step, sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul,
        one_mul, mul_one, hs, smul_sub, smul_smul, aux]
      module
    _ = _ := by
      rw [show 1-(a:ℂ)*a-d=0 by rw [sub_sub, hh, sub_self], zero_smul, add_zero]

-- Spectral projectors without partial division.
theorem projected (D : Op) (a r : ℂ) (hs : D*D=r^2 • (1:Op)) :
    (a • (1:Op) - I • D) * (r • (1:Op) + D) =
      (a-I*r) • (r • (1:Op)+D) := by
  simp [sub_mul, mul_add, Matrix.smul_mul, Matrix.mul_smul, smul_smul, hs]
  module

-- A shift is a sum of two fixed maps of neighboring spinors.
def shift {V : Type} [Add V] (j : Fin 3) (p q : V → V)
    (f : (Fin 3 → ℤ) → V) (x : Fin 3 → ℤ) : V :=
  p (f (Function.update x j (x j+1))) + q (f (Function.update x j (x j-1)))

theorem shiftLocal {V : Type} [Add V] (j : Fin 3) (p q : V → V)
    (f g : (Fin 3 → ℤ) → V) (x : Fin 3 → ℤ)
    (h : ∀ y : Fin 3 → ℤ, (∀ k, |y k-x k| ≤ if k=j then 1 else 0) → f y=g y) :
    shift j p q f x=shift j p q g x := by
  unfold shift
  congr 2
  all_goals
    apply h
    intro k
    by_cases hk : k=j
    · subst k; simp
    · simp [hk]

abbrev Spin := Matrix (Fin 2) (Fin 2) ℂ
def weyl (a x y z : ℂ) : Spin :=
  !![a-I*z,-y-I*x; y-I*x,a+I*z]
theorem product (a b c x y z : ℂ) :
    weyl a x 0 0 * weyl b 0 y 0 * weyl c 0 0 z =
    weyl (a*b*c-x*y*z) (x*b*c+a*y*z) (a*y*c-x*b*z) (a*b*z+x*y*c) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [weyl, Matrix.mul_apply, Fin.sum_univ_succ] <;>
    ring_nf <;> simp [Complex.I_sq] <;> ring

theorem fullSupport {V : Type} [Add V] (i j k : Fin 3) (u : i≠j) (v : i≠k)
    (w : j≠k) (p q r s t b : V → V) (f g : (Fin 3 → ℤ) → V) (x : Fin 3 → ℤ)
    (h : ∀ y : Fin 3 → ℤ, (∀ l, |y l-x l| ≤ 1) → f y=g y) :
    shift i p q (shift j r s (shift k t b f)) x =
    shift i p q (shift j r s (shift k t b g)) x := by
  apply shiftLocal
  intro a ha
  apply shiftLocal
  intro c hc
  apply shiftLocal
  intro d hd
  apply h
  intro l
  have hh := abs_sub_le (d l) (c l) (x l)
  have hi := abs_sub_le (c l) (a l) (x l)
  have h1 := ha l
  have h2 := hc l
  have h3 := hd l
  by_cases h : l=i
  · subst l; simp only [if_pos rfl,if_neg u,if_neg v] at h1 h2 h3; omega
  by_cases h' : l=j
  · subst l; simp only [if_pos rfl,if_neg h,if_neg w] at h1 h2 h3; omega
  simp only [if_neg h,if_neg h'] at h1 h2
  split at h3 <;> omega
end Walk
#print axioms Walk.xyz
#print axioms Walk.disp
#print axioms Walk.hermitian
#print axioms Walk.square
#print axioms Walk.inverse
#print axioms Walk.polynomial
#print axioms Walk.projected
#print axioms Walk.shiftLocal
#print axioms Walk.product
#print axioms Walk.fullSupport
