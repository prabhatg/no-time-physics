import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace Exchange
theorem common (a b d e t : ℝ) : (a+d)*t+e-((b+d)*t+e)=(a-b)*t := by ring

theorem relay (t d f b e r : ℝ) (he : e=t-d-f) (hr : r=t+d+b) :
    e+r=2*t+b-f := by linarith

theorem bias (t e₀ r₀ e₁ r₁ b : ℝ) (h₀ : e₀+r₀=b)
    (h₁ : 2*(e₁+r₁)=4*t+2*b+t) : 2*(e₁+r₁-e₀-r₀)=5*t := by linarith

theorem indist (x y a : ℝ) (h : a ≠ 0) : (x*a)*(y/a)=x*y := by
  rw [mul_div_assoc', mul_right_comm, mul_div_cancel_right₀ _ h]

theorem ray (c s x y v d : ℝ) (h : 0 < v) (k : 0 < d)
    (u : c^2+s^2=1) (w : x^2+y^2=1)
    (h₀ : v*c = d*x) (h₁ : v*s = d*y) : v=d ∧ c=x ∧ s=y := by
  have h₂ : v^2 = d^2 := by
    calc
      v^2 = v^2*(c^2+s^2) := by rw [u, mul_one]
      _ = (v*c)^2+(v*s)^2 := by ring
      _ = d^2*(x^2+y^2) := by rw [h₀,h₁]; ring
      _ = d^2 := by rw [w,mul_one]
  have eq : d=v := by nlinarith
  subst d
  exact ⟨rfl, mul_left_cancel₀ h.ne' h₀, mul_left_cancel₀ h.ne' h₁⟩

theorem slots (n s l : Nat) (h : n=s+l) : 2*n = 2*s+2*l := by omega
theorem loss (n m k l : Nat) (h : m ≤ n) (f : l ≤ k) : m+l ≤ n+k := by omega

#print axioms common
#print axioms ray
#print axioms indist
end Exchange
