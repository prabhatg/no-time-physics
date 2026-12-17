import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Peak

theorem volume (i : ℝ) :
    (i+1)^3-i^3 = 3*(i^2+i+1/3) := by ring

theorem weight (i : ℝ) (h : i ≥ 0) :
    0 < i^2+i+1/3 := by positivity

theorem regression (g x nu : ℝ) :
    (nu-g*x)+g*(x-g*nu) = (1-g^2)*nu ∧
    g*(nu-g*x)+(x-g*nu) = (1-g^2)*x := by constructor <;> ring

theorem potential (y p l : ℝ) :
    32*p*(l+y^3*(1-y^4)/4)-8*y^3*(1-y^4)*p = 32*p*l := by ring

theorem edge (x y p q : ℝ) :
    32*p*(x-y)+16*(x-y)*(q-p)=16*(x-y)*(q+p) := by ring

theorem cancel (x y p q : ℝ) :
    16*(x-y)*(q+p)+16*(y-x)*(p+q)=0 := by ring

theorem trace (k d u : ℝ) :
    k+d+u-3*(k-d/3-u)=4*u+2*d-2*k := by ring

theorem shell (inner outer : ℝ) :
    inner-(27*outer-inner)/26 = 27*(inner-outer)/26 := by ring

theorem bounded (k d u : ℝ) (hk : 0 ≤ k) (hd : 0 ≤ d) (hu : 0 ≤ u) :
    -(k+d+u) ≤ k-d/3-u ∧ k-d/3-u ≤ k+d+u := by constructor <;> linarith
#print axioms volume
#print axioms weight
#print axioms regression
#print axioms potential
#print axioms edge
#print axioms cancel
#print axioms trace
#print axioms shell
#print axioms bounded
end Peak
