import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Transfer
open Finset
-- A current on every edge simultaneously, incoming convention on the previous edge.
theorem local_gauss (l r n sea i j : ℤ) (h : r-l=n-sea) :
    (r-j)-(l-i)=(n+i-j)-sea := by omega

theorem total {ι : Type} [Fintype ι] (prev : ι ≃ ι) (n j : ι → ℤ) :
    ∑ i, (n i + j (prev i) - j i) = ∑ i, n i := by
  rw [sum_sub_distrib,sum_add_distrib,Equiv.sum_comp prev j]
  ring

theorem count_step (n rho l : ℝ) (r : 0<rho) (a : 0<l) :
    (n/(rho*l))*rho*l=n := by field_simp; ring

theorem record {ι : Type} [Fintype ι] (a b : ι → ℝ)
    (h : ∀ i, a i ^ 2+b i ^ 2=1) (x y : ι → ℝ) :
    ∑ i, ((a i*x i)*(a i*y i)+(b i*x i)*(b i*y i))=∑ i, x i*y i := by
  apply sum_congr rfl
  intro i _
  linear_combination x i*y i*h i

theorem isometry {A B C : Type} (a : A → A → ℝ) (b : B → B → ℝ)
    (c : C → C → ℝ) (U : A → B) (W : B → C)
    (u : ∀ x y, b (U x) (U y)=a x y) (w : ∀ x y, c (W x) (W y)=b x y)
    (x y : A) : c (W (U x)) (W (U y))=a x y := (w _ _).trans (u x y)

theorem insert_charge (l s : ℝ) : (l+s-l)+(l-(l+s))=0 := by ring

theorem work (a b c x s : ℝ) (h : s^2=1) :
    (a*x^2+b*(x+s/2)^2+c*x^2)/2-(a+b+c)*x^2/2=b/2*(1/4+s*x) := by
  linear_combination b/8*h

theorem balanced (b x : ℝ) :
    (b/2*(1/4+x)+b/2*(1/4-x))/2=b/8 := by ring

theorem nested (p q : ℝ) : p*q=q*p := mul_comm p q

theorem hop_missing {ι : Type} [Fintype ι] (L R : ι → ℤ)
    (f g : ι → ℝ) (H : ι → ι → ℝ)
    (hf : ∀ i, f i ≠ 0 → L i = 1 ∧ R i = 0)
    (hg : ∀ i, g i ≠ 0 → L i = 0 ∧ R i = 1)
    (loc : ∀ i j, H i j ≠ 0 → L i = L j ∨ R i = R j) :
    ∑ i, ∑ j, f i * H i j * g j = 0 := by
  apply sum_eq_zero
  intro i _
  apply sum_eq_zero
  intro j _
  by_cases a : f i = 0
  · simp [a]
  by_cases b : g j = 0
  · simp [b]
  have z : H i j = 0 := by
    by_contra ne
    have := loc i j ne
    have := hf i a
    have := hg j b
    omega
  simp [z]

theorem volume (d a b c e : ℝ) :
    (d+a)/2+(b+c)/2=(d+(a+b+c))/2 ∧
    (a+b)/2+(c+e)/2=(a+b+c+e)/2 := by constructor <;> ring

theorem schur (L R A B k : ℝ) (l : 0<L) (r : 0<R) (a : 0<A)
    (b : 0<B) (h : 0<k) :
    ((k/(L*A))*(k/(B*R))/(k/(A*B))) /
      ((1+B/L)*(1+A/R)) = k/((L+B)*(R+A)) := by
  field_simp
  ring

theorem reflect (x q s : ℝ) :
    (-x+(s-1)/2-s/4+(1/2-q))^2=(x-s/4+q)^2 := by ring

theorem outgoing (l s a b q : ℝ) (h : s^2=1) :
    a/2*(l+q-s/4)^2-(a/2*(l+q)^2-(a+b)*s*l/8) =
      (b-a)*s*l/8-a*s*q/4+a/32 := by
  linear_combination a/32*h

theorem stagger (x y d : ℝ) : ((x+d)+(y-d))/2=(x+y)/2 := by ring

theorem active (a b t : ℝ) (hb : 0<b) (ht : 0<t) : a*t/(b*t)=a/b := by
  field_simp
  ring

theorem mismatch (a b c : ℝ) (hb : 0<b) (hc : 0<c) :
    (a/c)/(b*c)=(a/b)/c^2 := by field_simp; left; ring
end Transfer
#print axioms Transfer.local_gauss
#print axioms Transfer.total
#print axioms Transfer.count_step
#print axioms Transfer.record
#print axioms Transfer.isometry
#print axioms Transfer.insert_charge
#print axioms Transfer.work
#print axioms Transfer.balanced
#print axioms Transfer.nested
#print axioms Transfer.hop_missing
#print axioms Transfer.volume
#print axioms Transfer.schur
#print axioms Transfer.reflect
#print axioms Transfer.outgoing
#print axioms Transfer.stagger
#print axioms Transfer.active
#print axioms Transfer.mismatch

-- Same occupation correction c at both windings. Charge scale one.
theorem Transfer.wind (a s c : ℝ) :
    (a/2*((-1+s/2)^2-1)+c) - (a/2*(s/2)^2+c) = -a*s/2 := by ring

theorem Transfer.width (m r a b : ℝ) (hm : 0<m) (hr : 0<r)
    (ha : 0<a) (hab : a<b) : m/(r*b)<m/(r*a) :=
  div_lt_div_of_pos_left hm (by positivity) (mul_lt_mul_of_pos_left hab hr)
#print axioms Transfer.wind
#print axioms Transfer.width
