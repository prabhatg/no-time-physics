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
namespace N
noncomputable section
variable (a b c d m x y z t p r u v w : ℝ)
-- One fixed positive spectral atom suffices to obstruct a fast tail.
theorem lower (hs : 0 < x) (hb : 0 ≤ b) (h : b ≤ x) (hw : 0 < w)
    (e : w ≤ (x+b)*y) : w/2 ≤ x*y := by
  have hy : 0 ≤ y := by
    by_contra! k
    nlinarith [mul_neg_of_pos_of_neg (show 0 < x+b by linarith) k]
  nlinarith [mul_le_mul_of_nonneg_right h hy]

theorem noFast (hs : 0 < x) (hb : 0 ≤ b) (h : b ≤ x) (hw : 0 < w)
    (e : w ≤ (x+b)*y) (u1 : x*x*y ≤ c) (u2 : 2*c < w*x) : False := by
  have l := lower b x y w hs hb h hw e
  nlinarith [mul_le_mul_of_nonneg_right l hs.le]

theorem noTube (e : w ≤ y) (hw : 0 ≤ w) (k : y^2 ≤ c*p)
    (g : c*p < w^2) : False := by nlinarith

theorem missing (h : y^2 ≤ p*x) : (1-p)*y^2 ≤ p*(x-y^2) := by nlinarith
theorem noise (h : x^2 ≤ 4*y*z) : x ≤ y+z ∨ y+z < 0 := by
  by_cases q : y+z < 0
  · exact Or.inr q
  · left; nlinarith [sq_nonneg (y-z)]

def poly (a b c d t : ℝ) := a+b*t+c*t*(t+1)/2+d*t*(t+1)*(t+2)/6
theorem bd : poly 1 (-9) 16 (-8) x = -(x-1)*(2*x-3)*(2*x-1)/3 := by unfold poly;ring
theorem sharp : poly 5 (-25) 36 (-16) x = -(x-1)*(2*x-3)*(4*x-5)/3 := by unfold poly;ring
theorem bridge : poly 5 (-25) 36 (-16) x =
    poly 1 (-9) 16 (-8) x + 4*poly 1 (-4) 5 (-2) x := by unfold poly;ring
theorem tangent : poly 5 (-25) 36 (-16) (1+x) =
    -x/3+2*x^2-8*x^3/3 := by unfold poly;ring
theorem roots : poly 1 (-9) 16 (-8) (1/2)=0 ∧
    poly 5 (-25) 36 (-16) (1/2)=1 := by unfold poly;norm_num

theorem arbitraryList (α : Type) [Fintype α] (g q : α → ℝ)
    (n : a+∑ i, q i * g i = 1) :
    (a+∑ i, g i ≤ 0) ↔ (1 ≤ ∑ i, (q i-1)*g i) := by
  simp only [sub_mul,one_mul,Finset.sum_sub_distrib]
  constructor <;> intro k <;> linarith

theorem design : 1-2*(1+p)*(x-1/2)+(x-1/2)*(x-1)*y =
    1-(2+2*p)*x+(1+p)+(x*x-3*x/2+1/2)*y := by ring
theorem sign : 1-2*(1+p)*(1-1/2)+(1-1/2)*(1-1)*y = -p := by ring
theorem stable (e : 2*a+b=2) : a+b ≤ 0 ↔ 2 ≤ a := by constructor <;> intro k <;> linarith

theorem pilot : (4*x*d^2)*(t^2/8)=(d^2/2)*(x*t^2) := by ring
theorem pair : (3*d^2/4)*(2/3)=d^2/2 := by ring
theorem tail : (3*m^2*d^4/4)/3=m^2*(d^2/2)^2 := by ring
theorem mass : (4*r*x=m^2) → r*t^2*x=(m*t)^2/4 := by
  intro e; rw [mul_pow,← e];ring

theorem falling (n k : ℕ) (h : k ≤ n) :
    n.factorial = n.descFactorial k * (n-k).factorial := by
  rw [mul_comm,Nat.factorial_mul_descFactorial h]

theorem lag : 1-x+x^2/6=1-2*x/2+x^2/(2*3) := by ring
theorem trace (e : p*a=3*d/4) : 2*p*a/3=d/2 := by linarith
theorem massless (h : x > 0) : 0 < x+m^2 := by positivity
theorem cone (h : 0 < x) (hm : 0 ≤ m) : x/(x+m) ≤ 1 := by
  apply (div_le_iff₀ (by positivity : 0 < x+m)).mpr
  linarith

theorem curv : (6*x-1)*y + y = 6*x*y := by ring
theorem conformal (e : (6*x-1)*y=2*y) (h : y ≠ 0) : x=1/2 := by
  have k : 6*x-1 = 2 := mul_right_cancel₀ h e
  linarith

theorem heat (h : 0 < x) (k : 0 < y) : 0 < x*y := mul_pos h k
theorem charge (h : a ≠ 0) (e : x*a=a*y) : x=y := by
  apply mul_right_cancel₀ h
  rw [e,mul_comm]
theorem dark (e : x=(1-6/6)*y) : x=0 := by rw [e];ring
theorem precision (h : 0 < p) (e : x*p=1-p) : x ≤ 1/1000000 ↔ 1000000 ≤ 1000001*p := by
  constructor
  · intro k; nlinarith [mul_le_mul_of_nonneg_right k h.le]
  · intro k; by_contra! l; nlinarith [mul_lt_mul_of_pos_right l h]
end
end N
#print axioms N.lower
#print axioms N.noFast
#print axioms N.noTube
#print axioms N.missing
#print axioms N.noise
#print axioms N.bd
#print axioms N.sharp
#print axioms N.bridge
#print axioms N.tangent
#print axioms N.roots
#print axioms N.arbitraryList
#print axioms N.design
#print axioms N.sign
#print axioms N.stable
#print axioms N.pilot
#print axioms N.pair
#print axioms N.tail
#print axioms N.mass
#print axioms N.falling
#print axioms N.lag
#print axioms N.trace
#print axioms N.massless
#print axioms N.cone
#print axioms N.curv
#print axioms N.conformal
#print axioms N.heat
#print axioms N.charge
#print axioms N.dark
#print axioms N.precision
