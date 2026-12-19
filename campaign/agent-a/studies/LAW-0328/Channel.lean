import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Channel
variable (x y z a b c d p q s e w : ℝ)

noncomputable def lateral (u A v g : ℝ) := v+u/2*(g+(1+v)*A*(1+3*v))
theorem averaged (u A : ℝ) :
    w*lateral u A x a + (1-w)*lateral u A y b -
      lateral u A (w*x+(1-w)*y) (w*a+(1-w)*b) =
    3*u*A/2*(w*(1-w)*(x-y)^2) := by
  unfold lateral
  ring
theorem two_endpoints (u A : ℝ) :
    (lateral u A 0 0 + lateral u A (2*x) (2*y))/2 -
    lateral u A x y = u*x*(3*A*x)/2 := by unfold lateral;ring
theorem derivative_error (u A : ℝ) :
    (lateral u A 0 0 + lateral u A (2*x) (2*y))/2 -
    lateral u A x (y-x*(3*A*x)) = u*x*(3*A*x) := by unfold lateral;ring

theorem thermal_separates (slope : y = x+z*(a+b)) (hz : z ≠ 0)
    (cold : x = a+b+c) : (y-x)/z-a=b ∧ x-(y-x)/z=c := by
  constructor <;> rw [slope] <;> field_simp
  linarith
theorem branches (h : x*(1-x)=y*(1-y)) : x=y ∨ x=1-y := by
  have q : (x-y)*(x+y-1)=0 := by linarith
  rcases mul_eq_zero.mp q with g|g
  · left;linarith
  · right;linarith

theorem shell (j m h : ℝ) : (h+j+1)+(m-j-1)=(h+j)+(m-j) := by ring
theorem cutoff (j m : ℕ) (g : j ≤ m) (k : m-j=0) : j=m := by omega
theorem parity (h : p+q=1) (g : x=p-q) : 4*p*q=1-x^2 := by
  rw [g]
  nlinarith [congrArg (fun t : ℝ => t^2) h]
theorem chsh (hz : z ≠ 0) (h : z^2=e^2+s^2) :
    e*(e/z)+e*(e/z)+s*(s/z)-s*(-s/z)=2*z := by
  field_simp
  linarith
theorem threshold (h : s^2=1-x^2) (g : z^2=e^2+s^2) (hz : 0 ≤ z)
    (he : 0 ≤ e) (hx : 0 ≤ x) : 2*z>2 ↔ e>x := by
  constructor
  · intro a
    by_contra! b
    nlinarith
  · intro a
    by_contra! b
    nlinarith
theorem classical_bound (ha : a^2=1) (hb : b^2=1) (hc : c^2=1) (hd : d^2=1) :
    (a*(c+d)+b*(c-d))^2=4 := by
  linear_combination (c+d)^2*ha + (c-d)^2*hb + (2+2*a*b)*hc + (2-2*a*b)*hd
theorem click (loss : q=1-p) :
    p^2*(a+b+c-d)+p*q*((x+y)+(x+z)+(w+y)-(w+z))+q^2*(1+1+1-1)
    =p^2*(a+b+c-d)+2*p*(1-p)*(x+y)+2*(1-p)^2 := by
  rw [loss];ring

variable {ι κ : Type} (F : Finset ι) (G : Finset κ)
theorem remote (A : ι → ℝ) (B : ι → κ → ℝ) (h : ∀ i ∈ F, ∑ j ∈ G, B i j=1) :
    (∑ i ∈ F, ∑ j ∈ G, A i*B i j) = ∑ i ∈ F, A i := by
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.mul_sum,h i hi,mul_one]
theorem diagonal_trace (v : ι → ℝ) (m : ι → ℕ) (inj : Function.Injective m)
    (i j : ι) (ne : i ≠ j) :
    (if m i=m j then v i*v j else 0)=0 := by
  exact if_neg (fun t => ne (inj t))
theorem scaling (l : ℝ) (h : l ≠ 0) : (x/l)*(l*y)=x*y := by
  field_simp;ring
end Channel
#print axioms Channel.averaged
#print axioms Channel.two_endpoints
#print axioms Channel.derivative_error
#print axioms Channel.thermal_separates
#print axioms Channel.branches
#print axioms Channel.shell
#print axioms Channel.cutoff
#print axioms Channel.parity
#print axioms Channel.chsh
#print axioms Channel.threshold
#print axioms Channel.classical_bound
#print axioms Channel.click
#print axioms Channel.remote
#print axioms Channel.diagonal_trace
#print axioms Channel.scaling
