import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Sky
variable (a b c d x y z t u v w r h q k m : ℝ)
-- Four count residues and the real/imaginary parts of their normalized DFT.
theorem parseval4 :
    ((a+b+c+d)/2)^2+((a-b+c-d)/2)^2+
    2*((a-c)/2)^2+2*((d-b)/2)^2=a^2+b^2+c^2+d^2 := by ring
theorem inverse4 :
    ((a+b+c+d)/2+(a-b+c-d)/2+2*((a-c)/2))/2=a := by ring
noncomputable def mode1 (a b c d : ℝ) := ((a-c)/2,(d-b)/2)
theorem phase4 :
    mode1 d a b c=((mode1 a b c d).2,-(mode1 a b c d).1) ∧
    (d-a+b-c)/2= -((a-b+c-d)/2) ∧ d+a+b+c=a+b+c+d := by
  unfold mode1
  simp only [Prod.mk.injEq]
  exact ⟨⟨True.intro,by ring⟩,by ring,by ring⟩
theorem sharp_count :
    (a/2)^2+(a/2)^2+(a/2)^2+(a/2)^2=a^2 := by ring
theorem fluctuation (p : v ≠ 0) :
    (q^2*r*v)/(v^2)=q^2*r/v := by field_simp;ring
theorem same_source (p : x ≠ 0) : (q/x)^2*(x^2*r)=q^2*r := by field_simp;ring
theorem bridge (p : v ≠ 0) (g : w ≠ 0) (j : u ≠ 0) :
    u/(u*v)-1/w=(w/v-1)/w := by
  field_simp
  ring
theorem conditioned (p : v ≠ 0) (g : w ≠ 0) (j : u ≠ 0) :
    (u-(v/w)*u-(u/w)*v+(u/w)*(v/w)*w)/(u*v)=1/v-1/w := by
  field_simp
  ring
theorem nonnegative (p : 0 < v) (g : v ≤ w) : 0 ≤ w/v-1 := by
  exact sub_nonneg.mpr ((le_div_iff₀ p).mpr (by linarith))
theorem noise_zero (p : 0<x) (g : 0<r) (obs : q^2*r/x=0) : q=0 := by
  have t := (div_eq_zero_iff.mp obs).resolve_right p.ne'
  exact sq_eq_zero_iff.mp ((mul_eq_zero.mp t).resolve_right g.ne')
theorem gram4 (p : x^2+y^2+z^2=1+2*x*y*z) :
    -8+16*(x^2+y^2+z^2)-64*x*y*z=8-32*x*y*z := by linear_combination 16*p
theorem iso_zero (p : r^2=3) (g : t=2*r-3) :
    (1+t)^2-4*(1-t)=0 := by rw [g];linear_combination 4*p
theorem fixed_metric (p : t ≠ 0) (g : x ≠ 0) :
    (r/t/x^3)*(t*u)*(x*v)^3=r*u*v^3 := by field_simp;ring
end Sky
#print axioms Sky.parseval4
#print axioms Sky.inverse4
#print axioms Sky.phase4
#print axioms Sky.sharp_count
#print axioms Sky.fluctuation
#print axioms Sky.same_source
#print axioms Sky.bridge
#print axioms Sky.conditioned
#print axioms Sky.nonnegative
#print axioms Sky.noise_zero
#print axioms Sky.gram4
#print axioms Sky.iso_zero
#print axioms Sky.fixed_metric
