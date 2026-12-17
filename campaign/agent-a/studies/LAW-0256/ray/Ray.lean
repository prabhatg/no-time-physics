import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
namespace Ray
-- Fix an arbitrary covector slot j. H = u^i ∂i∂j y = u^i ∂j∂i y.
-- gradS follows by differentiating S² and dividing by 2.
theorem acceleration (S H gradS DS uj aj : ℝ) (nz : S ≠ 0)
    (grad : S*gradS=S*H) (prod : H=S*aj+uj*DS) :
    aj = gradS/S - uj*(DS/S) := by
  have h := mul_left_cancel₀ nz grad
  field_simp
  linarith
theorem projectedCurl (S h d1 d2 : ℝ) (nz : S ≠ 0)
    (a : S*d1=h) (b : S*d2=h) : d1=d2 := by
  exact mul_left_cancel₀ nz (a.trans b.symm)
-- In an instantaneous orthonormal rest frame the time row vanishes.
-- The spatial block is symmetric, so tr(B²) is its squared norm.
theorem shear (x y z a b c : ℝ) :
    let t := x+y+z
    x^2+y^2+z^2+2*(a^2+b^2+c^2) =
    t^2/3+((x-t/3)^2+(y-t/3)^2+(z-t/3)^2+2*(a^2+b^2+c^2)) := by
  dsimp
  ring
theorem raychaudhuri (x y z a b c divA Dt : ℝ)
    (product : divA=Dt+x*x+y*y+z*z+a*a+a*a+b*b+b*b+c*c+c*c) :
    let t := x+y+z
    let sigma2 := (x-t/3)^2+(y-t/3)^2+(z-t/3)^2+2*(a^2+b^2+c^2)
    Dt= -t^2/3-sigma2+divA := by
  dsimp
  linear_combination -product
-- Reflection center, Hessian entries h1, h2. lp denotes Δp, v denotes ∂t p.
theorem expansion (p v lp h1 h2 t : ℝ) (nz : p ≠ 0)
    (quot : t*p^2= -lp*p+(h1+h2)*v) :
    t= -lp/p+(h1+h2)*v/p^2 := by
  field_simp
  linear_combination p*quot
theorem divAcceleration (p v lp h1 h2 : ℝ) (nz : p ≠ 0) :
    -(lp-(h1^2+h2^2)/p)/p + (h1+h2)*v/p^2 =
    -lp/p+(h1+h2)*v/p^2+((-h1/p)^2+(-h2/p)^2) := by
  field_simp
  ring
theorem localWork (p y lap : ℝ) :
    32*p*(lap+y^3*(1-y^4)/4)-8*y^3*(1-y^4)*p=32*p*lap := by ring
theorem signPair (p lap : ℝ) :
    32*(-p)*(-lap)=32*p*lap := by ring
theorem indistinguishable (x y p : ℝ) (a : p ≤ 101*x/100)
    (b : 99*y/100 ≤ p) : 99*y ≤ 101*x := by linarith
#print axioms acceleration
#print axioms projectedCurl
#print axioms shear
#print axioms raychaudhuri
#print axioms expansion
#print axioms divAcceleration
#print axioms localWork
#print axioms signPair
#print axioms indistinguishable
end Ray
