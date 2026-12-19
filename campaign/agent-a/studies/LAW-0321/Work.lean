import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
open Finset
namespace Work
variable {ι κ : Type} [Fintype ι] [Fintype κ]

theorem shell (e f b : ℝ) : f+(b+e-f)=e+b := by ring

theorem energy_shift (e f b c : ℝ) : (f+c)+(b+e-(f+c))=e+b := by ring

-- p and r are unnormalized Boltzmann factors. T is the conditional transition matrix.
theorem exponential (p : ι → ℝ) (r : κ → ℝ) (T : ι → κ → ℝ)
    (pos : ∀ i, p i ≠ 0) (col : ∀ j, ∑ i,T i j=1) :
    ∑ i, ∑ j,p i*T i j*(r j/p i) = ∑ j,r j := by
  rw [sum_comm]
  apply sum_congr rfl
  intro j _
  have h : ∀ i,p i*T i j*(r j/p i)=T i j*r j := by
    intro i
    field_simp [pos i]
    ring
  simp_rw [h]
  rw [←sum_mul,col,one_mul]

theorem locked (p : ι → ℝ) (T : ι → κ → ℝ)
    (row : ∀ i, ∑ j,T i j=1) : ∑ i, ∑ j,p i*T i j = ∑ i,p i := by
  simp_rw [← mul_sum,row,mul_one]

theorem rotate (x y z : ℝ) : (x+y-z)+(z-y)=x := by ring

theorem collision (p q : ℝ) (h : p+q≠0) :
    p*(q/(p+q))=q*(p/(p+q)) ∧ p/(p+q)+q/(p+q)=1 := by
  constructor <;> field_simp
  ring

theorem detailed (P M : ι → ℝ) (T : ι → ι → ℝ)
    (row : ∀ i, ∑ j,T i j=1) (h : ∀ i j,P i*T i j=M j*T j i) (j : ι) :
    ∑ i,P i*T i j=M j := by
  simp_rw [fun i => h i j]
  rw [←mul_sum,row, mul_one]

theorem layer (p q a b : ℝ) (h : p*a=q*b) :
    (p-p*a+q*b=p) ∧ (q-q*b+p*a=q) := by constructor <;> linarith

theorem independent (a b c d : ℝ) : (a*b)*(c*d)=(a*d)*(c*b) := by ring

theorem unmix (x y z t : ℝ) :
    2*(x*z+y*t)-(x+y)*(z+t)=(x-y)*(z-t) := by ring

theorem shifted (x q a : ℝ) :
    a/2*((x+q)^2+(x-q)^2-2*x^2)=a*q^2 := by ring

theorem charge (l r n sea q : ℤ) (h : r-l=n-sea) :
    (r+q)-l=n-sea+q ∧ r-(l+q)=n-sea-q := by omega

theorem kinetic (x y b : ℝ) : (x+b)-(y+b)=x-y := by ring

theorem copy (vis hid : ℝ) (h : hid=vis) (v : 0<vis) :
    5*hid < 27*vis := by linarith
end Work
#print axioms Work.shell
#print axioms Work.energy_shift
#print axioms Work.exponential
#print axioms Work.locked
#print axioms Work.rotate
#print axioms Work.collision
#print axioms Work.detailed
#print axioms Work.layer
#print axioms Work.independent
#print axioms Work.unmix
#print axioms Work.shifted
#print axioms Work.charge
#print axioms Work.kinetic
#print axioms Work.copy
