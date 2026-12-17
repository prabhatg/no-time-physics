import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Source

theorem product (x y c : ℝ) :
    c*(y^2-x^2)-2*x*c*(y-x)=c*(y-x)^2 := by ring

theorem reduction (y p h D L : ℝ) :
    4-4*(1-y^4)^2+32*(p^2-D) =
    4*y^8+32*h*y*p+
    16*(2*p^2+2*y*(L+y^3*(1-y^4)/4-h*p)-(2*y*L+2*D)) := by ring

theorem difference (W V Lw Lv y2pp Ly2 b : ℝ)
    (h : W-Lw=b+16*(y2pp-Ly2)) (k : V-Lv=b) :
    W-V-16*y2pp=Lw-Lv-16*Ly2 := by linarith

theorem modeWork (k w p F : ℝ) :
    p*(F-k^2*w)+k^2*w*p=F*p := by ring

theorem edgeSum (x y c : ℝ) :
    x*c*(y-x)+y*c*(x-y)= -c*(y-x)^2 := by ring

theorem jump (x y z : ℝ) :
    (z-x)^2 ≤ 2*((y-x)^2+(z-y)^2) := by nlinarith [sq_nonneg (x-2*y+z)]

theorem signed (a b : ℝ) (h : b≤4*a) :
    (16*a+b)/12 ≤ 5/3*((16*a-b)/12) := by linarith

theorem traceCap (u k d e : ℝ) (hk : k≥0) (hd : d≥0)
    (h : u+k+d≤e) :
    4*u+2*k+2*(5/3*d)≤4*e := by linarith

theorem normalization (s a j f : ℝ) :
    -s*(a*j)*f + s*(a*j)*4=s*a*j*(4-f) := by ring

theorem bootstrap (X J b : ℝ) (hx : X≥0) (hq : X≤J+b*X)
    (hb : b≤1/100000000) :
    99999999*X≤100000000*J := by nlinarith [mul_le_mul_of_nonneg_right hb hx]

theorem variance (x y : ℝ) : (x^2+y^2)/2 - ((x+y)/2)^2 = (x-y)^2/4 := by ring

theorem coherent (v u k a : ℝ) :
    ((v+u)^2+(v-u)^2)/2+k^2*a^2=v^2+(u^2+k^2*a^2) := by ring

theorem smallMotion (a v u : ℝ) :
    (a*u)^2+(a*v)^2=a^2*(u^2+v^2) := by ring
#print axioms product
#print axioms reduction
#print axioms difference
#print axioms modeWork
#print axioms edgeSum
#print axioms jump
#print axioms signed
#print axioms traceCap
#print axioms normalization
#print axioms bootstrap
#print axioms variance
#print axioms coherent
#print axioms smallMotion
end Source
