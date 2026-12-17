import Mathlib.Data.Real.Sqrt
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Thermal
-- Dimensionful plasma free energy F=-p. T (-dF/dT) = Ts = rho+p.
theorem freeTrace (rho p T s : ℝ) (h : T*s=rho+p) :
    4*(-p)-T*(-s)=rho-3*p := by linarith

theorem counterterm (j c h : ℝ) :
    (j+c)*(1+4*h) - (j*(1+4*h)+c)=4*c*h := by ring

theorem quality (x chi eps J N : ℝ) (h : N*chi*x+4*eps*J=0) :
    (N*chi)^2*x^2=(4*eps*J)^2 := by
  linear_combination (N*chi*x-4*eps*J)*h

theorem curvature (X Y s c R : ℝ) (a : R*c=X) (b : R*s= -Y)
    (d : c^2+s^2=1) : X*s+Y*c=0 ∧ X*c-Y*s=R := by
  rw [← a, show Y= -(R*s) by linarith]
  constructor
  · ring
  · linear_combination R*d

theorem angularScale (f M e r T w : ℝ) (h : 6*M^2*e^2=f^2)
    (k : w*f^2*r=3*M^2*e*T) (p : M ≠ 0) (q : e ≠ 0) :
    2*e*w*r=T := by
  apply mul_left_cancel₀ (show 3*M^2*e ≠ 0 by exact mul_ne_zero (mul_ne_zero (by norm_num) (pow_ne_zero 2 p)) q)
  linear_combination w*r*h + k

theorem drag (g v : ℝ) (p : 0≤g) : 0≤g*v^2 := mul_nonneg p (sq_nonneg _)
theorem localEnergy (v f d g t : ℝ) (k : d= -g*v-f) :
    v*d+v*f+t= -g*v^2+t := by rw [k];ring

theorem matchedForce (x d b : ℝ) (h : 2*d=b) :
    (x+d)^2-d^2=b*x+x^2 := by rw [← h];ring

theorem floquet (h d u : ℝ) (a : h=u^2+1)
    (c : u^2<d) (p : u≠0) : 1<h ∧ h<1+d := by
  constructor <;> nlinarith [sq_pos_of_ne_zero p]

theorem aboveBand (z q : ℝ) (k : 2*q^2≥1) (h : z=1+q^2) : 3≤2*z := by linarith

theorem workPair (x y u v : ℝ) :
    (x-y)*u+(y-x)*v=(x-y)*(u-v) := by ring

end Thermal
#print axioms Thermal.freeTrace
#print axioms Thermal.counterterm
#print axioms Thermal.quality
#print axioms Thermal.curvature
#print axioms Thermal.angularScale
#print axioms Thermal.drag
#print axioms Thermal.localEnergy
#print axioms Thermal.matchedForce
#print axioms Thermal.floquet
#print axioms Thermal.aboveBand
#print axioms Thermal.workPair
namespace Thermal
theorem tiltLaw (m H T c β M f p g : ℝ)
    (hot : m^2*f*M = c*β*T^4)
    (rad : 90*M^2*H^2=p^2*g*T^4) (hM : M ≠ 0) (hT : T ≠ 0) :
    m^2*(f*p^2*g)=90*c*β*M*H^2 := by
  apply mul_left_cancel₀ (mul_ne_zero hM (pow_ne_zero 4 hT))
  linear_combination 90*M^2*H^2*hot - M*m^2*f*rad

theorem tiltRoot (z h c β M f p g : ℝ)
    (hr : z^2*(f*p^2*g)=90*c*β*M*h^2)
    (hh : h>0) (hz : z≥0)
    (hf : f>0) (hp : p>0) (hg : g>0) :
    z/h = Real.sqrt (90*c*β*M/(f*p^2*g)) := by
  have eq : (z/h)^2 = 90*c*β*M/(f*p^2*g) := by
    rw [div_pow]
    apply (div_eq_div_iff (by positivity) (by positivity)).mpr
    exact hr
  rw [← eq,Real.sqrt_sq (by positivity)]

theorem lagDerivative (p u d s v B q t : ℝ)
    (h : u = -B*p - d*s + t) (hd : p=v*d) :
    v*u+s*p -q*v*p = -(B+q)*v*p+v*t := by
  rw [h,hd];ring
end Thermal
#print axioms Thermal.tiltLaw
#print axioms Thermal.tiltRoot
#print axioms Thermal.lagDerivative
