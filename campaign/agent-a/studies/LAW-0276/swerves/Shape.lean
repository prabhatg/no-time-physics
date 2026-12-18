import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Swerve
theorem source (q n x : ℝ) (hq : 0 ≤ q) (hn : 0 ≤ n) (h : q*n = -x) :
    x ≤ 0 := by linarith [mul_nonneg hq hn]
theorem collision (p e m : ℝ) (he : 0 < e) (hm : 0 ≤ m)
    (h : p^2+m^2=e^2) :
    e-m ≤ p^2/e ∧ p^2/e ≤ 2*(e-m) := by
  have h1 : m ≤ e := by nlinarith
  constructor
  · rw [le_div_iff₀ he]
    nlinarith
  · rw [div_le_iff₀ he]
    nlinarith [sq_nonneg (e-m)]
theorem redshift (K P D J : ℝ) (h : D + 3*(K+P)=J) (hp : 3*P ≤ 2*K) :
    J ≤ D+5*K := by linarith
theorem hot (K P : ℝ) (h : 6065/10000*(1/10) ≤ K) (hp : K ≤ 3*P) :
    (5/100:ℝ)*(26/100) < P := by linarith
theorem spectral (k d temp mu y : ℝ) (h4 : y=0) (h3 : k=temp)
    (h2 : d-3*k= -mu) (h1 : -2*d=0) (h23 : 4*k=2*temp) :
    k=0 ∧ d=0 ∧ temp=0 ∧ mu=0 ∧ y=0 := by
  exact ⟨by linarith,by linarith,by linarith,by linarith, h4⟩
end Swerve
#print axioms Swerve.source
#print axioms Swerve.collision
#print axioms Swerve.redshift
#print axioms Swerve.hot
#print axioms Swerve.spectral
