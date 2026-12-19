import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace Scatter
open Finset

theorem port_count {d a b : ℕ} (hd : 1 < d) (h : d ^ a = d ^ b) : a = b :=
  (pow_right_strictMono₀ hd).injective h

theorem sector_match {A B L : Type} (f : A ≃ B) (a : A → L) (b : B → L)
    (h : ∀ i, b (f i) = a i) (l : L) :
    Nonempty ({x // a x = l} ≃ {y // b y = l}) := by
  exact ⟨{ toFun := fun x => ⟨f x, (h x).trans x.property⟩
           invFun := fun y => ⟨f.symm y, by rw [← h, f.apply_symm_apply];exact y.property⟩
           left_inv := fun x => Subtype.ext (f.symm_apply_apply x)
           right_inv := fun y => Subtype.ext (f.apply_symm_apply y) }⟩

theorem symmetry_obstruction {α β : Type} (u : α → β) (p : α → α)
    (hu : Function.Injective u) (h : ∀ x, u (p x) = u x) : ∀ x, p x = x :=
  fun x => hu (h x)

theorem bare_swap {α β : Type} (u : α × α → β) (hu : Function.Injective u)
    (h : ∀ x y, u (y,x) = u (x,y)) (x y : α) : y = x :=
  congrArg Prod.fst (hu (h x y))

theorem online (w : ℕ) : ¬ ∀ k : ℕ, k ≤ w := by
  intro h
  have := h (w+1)
  omega

theorem cut_budget {ι : Type} (s : Finset ι) (w : ι → ℕ)
    (pos : ∀ i ∈ s, 1 ≤ w i) : s.card ≤ ∑ i ∈ s, w i := by
  simpa using (sum_le_sum pos)

theorem step (a i o : ℕ) (h : i = o) (hi : i ≤ a) : a-i+o=a := by omega

theorem schedule {A B : Type} (f : A → A) (g : B → B) (z : A × B) :
    Prod.map f id (Prod.map id g z) = Prod.map id g (Prod.map f id z) := rfl

theorem sector_zero (a b u : ℝ) (h : a*u=u*b) (hne : a ≠ b) : u=0 := by
  have t : (a-b)*u=0 := by linarith
  exact (mul_eq_zero.mp t).resolve_left (sub_ne_zero.mpr hne)

theorem gauss (l r f : ℤ) : (f-l)+(r-f)=r-l := by omega
theorem flux_cost (f : ℝ) : (f+1)^2-f^2=2*f+1 := by ring
theorem balance (a b F G x : ℝ) :
    (a-F)*x+(a-F)*(1-x)+F=a ∧ (b-G)*(1-x)+(b-G)*x+G=b := by
  constructor <;> ring
theorem shell (a b x : ℝ) :
    (a*x)*(b*(1-x))=a*b*x*(1-x) ∧ (a*(1-x))*(b*x)=a*b*x*(1-x) := by
  constructor <;> ring
theorem threshold (a b x m : ℝ) (h : a*b*x*(1-x)=m^2) (hab : 0 ≤ a*b) :
    4*m^2 ≤ a*b := by
  nlinarith [mul_nonneg hab (sq_nonneg (2*x-1))]
theorem boost (a b F G k l : ℝ) (h : k*l=1) :
    (k*a-k*F)*(l*b-l*G)=(a-F)*(b-G) := by
  linear_combination ((a-F)*(b-G))*h
theorem detune (a b F : ℝ) :
    (a-F)*(b-F)=a*b-F*(a+b)+F^2 := by ring
theorem polynomial (d e y z a b k : ℤ) (ha : d+e=a) (hb : y+z=b)
    (h : d*y=k) (g : e*z=k) : b*d^2-a*b*d+a*k=0 := by
  subst a;subst b
  linear_combination -d*g-e*h
theorem discriminant (d a b k : ℤ) (h : b*d^2-a*b*d+a*k=0) :
    (2*b*d-a*b)^2=a*b*(a*b-4*k) := by linear_combination 4*b*h
theorem divisor (s z k : ℤ) (h : z^2=s*(s-4*k)) :
    (s-2*k-z)*(s-2*k+z)=4*k^2 := by linear_combination -h

-- The two quadratics share a root only if coefficients match or the root
-- solves a nontrivial linear relation over the coefficient field.
theorem unique_label (u v w z x : ℝ)
    (h : x^2-u*x+v=0) (g : x^2-w*x+z=0) :
    (u=w ∧ v=z) ∨ (u≠w ∧ (u-w)*x=v-z) := by
  by_cases t : u=w
  · subst u;left;constructor;rfl;linarith
  · right;exact ⟨t,by linarith⟩

theorem rounding (p q x y : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hx : |x| ≤ 1/2) (hy : |y| ≤ 1/2) :
    |(p+x)*(q+y)-p*q| ≤ (p+q)/2+1/4 := by
  rw [show (p+x)*(q+y)-p*q=p*y+q*x+x*y by ring]
  refine le_trans (abs_add_le _ _) ?_
  have h := abs_add_le (p*y) (q*x)
  rw [abs_mul,abs_mul,abs_of_nonneg hp,abs_of_nonneg hq] at h
  rw [abs_mul]
  nlinarith [mul_le_mul_of_nonneg_left hy hp,mul_le_mul_of_nonneg_left hx hq,
    mul_le_mul hx hy (abs_nonneg y) (by norm_num)]

theorem gate_norm (a b c d : ℝ) :
    ((a-d)^2+(b+c)^2+(c-b)^2+(d+a)^2)/2=a^2+b^2+c^2+d^2 := by ring
theorem interference (r t : ℝ) (h : r^2+t^2=1) :
    ((1+r)^2+t^2)/4=(1+r)/2 := by linear_combination h/4
theorem visibility (p q : ℝ) :
    (p*q+(1-p)*(1-q))-(p*(1-q)+(1-p)*q)=(2*p-1)*(2*q-1) := by ring

theorem ruler (t l : ℝ) (h : l ≤ t) :
    t-Real.sqrt ((t-l)^2)=l := by rw [Real.sqrt_sq (by linarith : 0 ≤ t-l)];ring
theorem dilation (t l d c : ℝ) :
    (d*(c*t)^2=d*c^2*t^2) ∧ (d*(c*t-c*l)^2=d*c^2*(t-l)^2) := by
  constructor <;> ring
end Scatter
#print axioms Scatter.port_count
#print axioms Scatter.sector_match
#print axioms Scatter.symmetry_obstruction
#print axioms Scatter.bare_swap
#print axioms Scatter.online
#print axioms Scatter.cut_budget
#print axioms Scatter.step
#print axioms Scatter.schedule
#print axioms Scatter.sector_zero
#print axioms Scatter.gauss
#print axioms Scatter.flux_cost
#print axioms Scatter.balance
#print axioms Scatter.shell
#print axioms Scatter.threshold
#print axioms Scatter.boost
#print axioms Scatter.detune
#print axioms Scatter.polynomial
#print axioms Scatter.discriminant
#print axioms Scatter.divisor
#print axioms Scatter.unique_label
#print axioms Scatter.rounding
#print axioms Scatter.gate_norm
#print axioms Scatter.interference
#print axioms Scatter.visibility
#print axioms Scatter.ruler
#print axioms Scatter.dilation
