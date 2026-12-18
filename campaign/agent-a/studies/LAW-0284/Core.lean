import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Joint
-- A torus with four chosen periods. The lifted signs act on integer winding.
abbrev Sign := {s : ℝ // s*s=1}
abbrev SpinChoice := Fin 4 → Sign
noncomputable def chi (s : SpinChoice) (w : Fin 4 → ℤ) : ℝ :=
  ∏ i, (s i).val ^ (w i)
def cycle (j : Fin 4) : Fin 4 → ℤ := fun i => if j=i then 1 else 0
theorem holonomy (s : SpinChoice) (j : Fin 4) :
    chi s (cycle j) = (s j).val := by
  simp [chi,cycle,ite_apply]
theorem faithful {s t : SpinChoice} (h : chi s = chi t) : s=t := by
  funext j
  apply Subtype.ext
  rw [← holonomy s j,← holonomy t j,h]
theorem addLoop (s : SpinChoice) (a b : Fin 4 → ℤ) :
    chi s (a+b) = chi s a * chi s b := by
  unfold chi
  rw [← Finset.prod_mul_distrib]
  apply Finset.prod_congr rfl
  intro i _
  have hn : (s i).val ≠ 0 := by
    intro hh
    have h := (s i).property
    simp [hh] at h
  exact zpow_add₀ hn _ _
theorem contractible (s : SpinChoice) : chi s 0=1 := by simp [chi]
theorem edge (s : Sign) (a b : ℝ) : (s.val*a)*(s.val*b)=a*b := by
  calc
    _ = (s.val*s.val)*(a*b) := by ring
    _ = _ := by rw [s.property, one_mul]
theorem reindex {X : Type} (haar : (X → ℝ) → ℝ) (flip : X → X)
    (invariant : ∀ f, haar (f ∘ flip) = haar f) (aper per : X → ℝ)
    (law : ∀ x, aper x = per (flip x)) : haar aper = haar per := by
  rw [show aper=per ∘ flip from funext law, invariant]
theorem zeroCost (z z' : ℝ) (hz : z≠0) (h : z'=z) (log : ℝ → ℝ)
    (hl : log 1=0) : -log (z'/z)=0 := by rw [h,div_self hz,hl,neg_zero]

-- One elimination step. A linear shear with inverse obtained by subtraction.
theorem pivot (a x u v : ℝ) (ha : a ≠ 0) :
    a*x^2+2*x*u+v = a*(x+u/a)^2 + (a*v-u^2)/a := by field_simp; ring
theorem pairRotation (a x y : ℝ) :
    2*a*x*y = a*((x+y)^2-(x-y)^2)/2 := by ring
theorem pairSigns (a : ℝ) (ha : 0<a) : 0<2*a ∧ 2*(-a)<0 := by
  constructor <;> linarith
theorem boxSigns : (0:ℚ)<5922944/11583 ∧ (0:ℚ)<3783008205879832960/4030142118666471
    ∧ (0:ℚ)<243489983285211392/447793568740719 := by norm_num

-- At a center the active rays of a doubled volume are an orthonormal frame.
theorem force (c : Fin 4 → ℝ) (r : Fin 4 → Fin 4 → ℝ)
    (orth : ∀ i j, ∑ k, r i k * r j k = if i=j then 1 else 0)
    (balanced : ∀ k, ∑ i, c i * r i k = 0) : ∀ j, c j = 0 := by
  intro j
  calc
    c j = ∑ i, c i * (∑ k, r i k * r j k) := by simp [orth]
    _ = ∑ k, (∑ i, c i * r i k) * r j k := by
      simp_rw [Finset.mul_sum,Finset.sum_mul,mul_assoc]
      rw [Finset.sum_comm]
    _ = 0 := by simp [balanced]
theorem darkMode (phase proj : ℝ) (cond : phase = -1 ∨ proj=0) :
    (1+phase)*proj=0 := by rcases cond with h|h <;> simp [h]
theorem simulate (rate stop step num : ℝ) :
    (2*rate)*(stop/2)=rate*stop ∧ (step/2)*(2*num)=step*num := by
  constructor <;> ring

#print axioms holonomy
#print axioms faithful
#print axioms addLoop
#print axioms contractible
#print axioms edge
#print axioms reindex
#print axioms zeroCost
#print axioms pivot
#print axioms pairRotation
#print axioms pairSigns
#print axioms boxSigns
#print axioms force
#print axioms darkMode
#print axioms simulate
end Joint

namespace Strict
-- Fixed K power accounting at the first two-source order
theorem slots (a m r extra : ℕ) (even : r%2=0)
    (old : 3*a + 4 + 2*m + 2*r + extra = 8)
    (central : r=0 → extra=0) :
    a=0 ∧ extra=0 ∧ ((m=2 ∧ r=0) ∨ (m=0 ∧ r=2)) := by omega

theorem spectrum (d c x y z w : ℝ) :
    d*(x^2+y^2+z^2+w^2)+2*c*(x*y+x*z+x*w+y*z+y*w+z*w) =
    ((d+3*c)*(x+y+z+w)^2 +
    (d-c)*((x+y-z-w)^2+(x-y+z-w)^2+(x-y-z+w)^2))/4 := by ring

theorem inverse (x y z w : ℝ) :
    (x+y+z+w)+(x+y-z-w)+(x-y+z-w)+(x-y-z+w)=4*x := by ring

theorem signs (d c h : ℝ) (h0 : 0<h) (lo : -h/4≤d)
    (hi : d≤h/4) (hc : h/2≤c) : d+3*c>0 ∧ d-c<0 := by
  constructor <;> linarith

theorem onlyOne (u v a b : ℝ) (h : 0<u) (first : u+a*v=0)
    (second : u+b*v=0) : a=b := by
  have hv : v≠0 := by
    intro eq
    rw [eq,mul_zero,add_zero] at first
    linarith
  exact mul_right_cancel₀ hv (by linarith : a*v=b*v)
#print axioms slots
#print axioms spectrum
#print axioms inverse
#print axioms signs
#print axioms onlyOne
end Strict
