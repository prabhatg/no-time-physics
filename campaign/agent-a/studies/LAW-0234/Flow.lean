import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Flow
-- Spatial stress and opposite null contractions.
theorem focus (t x z u v : ℝ) :
 ((t+2*u+z)+(t-2*u+z))/2 - ((t+2*v+x)+(t-2*v+x))/2 = z-x := by ring
theorem stress (x z sx sz h p d y : ℝ) (hy : y ≠ 0)
 (hx : x+h-sx=p) (hz : z+h-sz=p) (hs : y*(sz-sx) = -d) :
 z-x = -d/y := by
 apply (eq_div_iff hy).2
 linear_combination y*hz-y*hx+hs
theorem perfect (x z h p : ℝ) (hx : x+h=p) (hz : z+h=p) : z-x=0 := by
 linear_combination hz-hx
-- Time slice change, with proper displacement T.
theorem slice (g q X T W A F U : ℝ) :
 (g+q*T)+q*(X-T)=g+q*X ∧
 4*((W+F*T)-A+F*(X-T+U))=4*(W-A+F*(X+U)) := by
 constructor <;> ring
theorem physicalRicci (s sd X Xd q F A : ℝ) :
 (sd+2*F*q*X-q*Xd)+3*F*(s-q*X)+q*(F*X+A+Xd) =
 sd+3*F*s+q*A := by ring
theorem jacobian (y R x : ℝ) (h : x=y^2*R+3*y-3*y^2) :
 y*(6*y-3+2*y*R) = 3*y-2*x+4*R*y^2 := by
 linear_combination 2*h
theorem principal (u v c j k a b : ℝ) :
 (u^2*j+3*c*u^4)*a^2+6*c*u^2*v^2*a*b+(v^2*k+3*c*v^4)*b^2 =
 u^2*j*a^2+v^2*k*b^2+3*c*(u^2*a+v^2*b)^2 := by ring
theorem gradient (x y w D : ℝ) (h : w ≠ 0) :
 y*w*(3*y-(4*x-2*D/w)/3)=3*y^2*w-4*y*w*x/3+2*y*D/3 := by
 field_simp
 ring
theorem hubShift (c y X d l : ℝ) :
 -3*c*y^3*(l-X/(2*y))*y-c*y^3*(3*X+d)/2 =
 -3*c*y^4*l-c*y^3*d/2 := by
 by_cases h : y=0
 · simp [h]
 · field_simp
   ring
-- Correction of signs from the implicit constraint solve.
theorem shear (q y w L X S n b : ℝ) (hy : y ≠ 0) (hn : n=w*y) :
 n*(S-q*X/y^2)+b-2*(1+w)*q*(L-X/(2*y)) =
 n*S+b-2*(1+w)*q*L+q*X/y := by
 rw [hn]
 field_simp
 ring
theorem determinant (u v c j k : ℝ) :
 (u^2*j+3*c*u^4)*(v^2*k+3*c*v^4)-(3*c*u^2*v^2)^2 =
 u^2*v^2*(j*k+3*c*(v^2*j+u^2*k)) := by ring
theorem cancel (u v c l z D : ℝ) (hu : u ≠ 0) (hd : D ≠ 0) :
 -3*c*v^3*l + z/u*(-3*c*u^2*v^2)*(2*v^2*(3*v-2*z))*l/D =
 -3*c*v^3*l*(D+6*u*v^2*z-4*u*v*z^2)/D := by
 field_simp
 ring
theorem uniqueRoot (a b d x y : ℝ) (hd : 0<d) (ha : 0<a) (hx : 0<x) (hy : 0<y)
 (ex : d+b*x-a*x^2=0) (ey : d+b*y-a*y^2=0) : x=y := by
 have h : (y-x)*(d+a*x*y)=0 := by linear_combination y*ex-x*ey
 have hp : 0<d+a*x*y := add_pos hd (mul_pos (mul_pos ha hx) hy)
 exact (sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hp.ne')).symm
theorem empty (u x : ℝ) (h : x=3*u*(1-u)) : x ≤ 3/4 := by
 nlinarith [sq_nonneg (u-1/2)]
theorem stablePeak (P e C : ℝ) (h : C>1) (he : 0<e)
 (link : 3*P=e*(1-C)) : P<0 := by
 nlinarith [mul_pos he (sub_pos.mpr h)]
theorem counterflow (B t : ℝ) (hn : B*t ≠ 0) (hc : 2*t=(2+B)/2) :
 (2*t-(2+B)/2)^2-B^2*t^2<0 := by
 rw [hc,sub_self,←mul_pow]
 linarith [sq_pos_of_ne_zero hn]
theorem recordEquivalence (a b c : ℝ) (hc : c ≠ 0) :
 (a*c)^4*(b/c^4)=a^4*b := by field_simp; ring
#print axioms focus
#print axioms stress
#print axioms perfect
#print axioms slice
#print axioms physicalRicci
#print axioms jacobian
#print axioms principal
#print axioms gradient
#print axioms hubShift
#print axioms shear
#print axioms determinant
#print axioms cancel
#print axioms uniqueRoot
#print axioms empty
#print axioms stablePeak
#print axioms counterflow
#print axioms recordEquivalence
end Flow
