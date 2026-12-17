import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Response
-- The small light-mass logarithm cancels in both channels.
theorem ffs (x I J d L : ℝ) (hj : J=x*(L-1)) :
    J*(d-1)+I+(-x-I+3*J-J*d)=x*(2*L-3) := by rw [hj]; ring
theorem ffv (z I J d L : ℝ) (hj : J=z*(L-1)) :
    -4*I-4*(-z-I+(3-d)*J)-4*(d-1)*J-4*J-2*z=z*(14-12*L) := by rw [hj]; ring
theorem linked (L : ℝ) : 4*(2*L-3)+4*(-2*(L-1)) = -4 := by ring
theorem noScale (L : ℝ) (h : 2*L-3=0) : L-1 ≠ 0 := by linarith
-- Secular dependence after differentiating twice in the heavy mass squared
theorem primitiveDiff (s u z h : ℝ) (a : s+u*z ≠ 0) (b : s+u*(z+h) ≠ 0) :
    1/(s+u*z)-1/(s+u*(z+h))=u*h/((s+u*z)*(s+u*(z+h))) := by field_simp; ring
theorem tail (s u z : ℝ) (h : s ≠ 0) (g : s+u*z ≠ 0) :
    1/s-1/(s+u*z)=u*z/(s*(s+u*z)) := by field_simp
theorem commonScale (K s l a b : ℝ) :
    K*s*l-2*K*(2*s)*(l+a)+K*(3*s)*(l+b) = K*s*(3*b-4*a) := by ring
theorem smallStep (K s r l a b : ℝ) :
    K*(s*(1-r))*(l+a)-2*K*s*l+K*(s*(1+r))*(l+b) =
    K*s*((1-r)*a+(1+r)*b) := by ring
theorem contrast (A B s d u v w : ℝ) :
    (u+A+B*(s-d))-2*(v+A+B*s)+(w+A+B*(s+d))=u-2*v+w := by ring
theorem minimax (u v w e : ℝ) (a : u ≤ e) (b : -e ≤ v) (c : w ≤ e) :
    (u-2*v+w)/4 ≤ e := by linarith
theorem tight (u v w : ℝ) :
    let e := (u-2*v+w)/4
    let a := e-u
    let b := (u-w)/2
    (u+a=e ∧ v+a+b= -e ∧ w+a+2*b=e) := by dsimp; constructor; ring; constructor <;> ring
theorem oneCalibration (s B u : ℝ) : u+(-u-B*s)+B*s=0 := by ring
theorem bubble (a p q : ℝ) : (-3/2)*(-16*a^2*p)*(8*q)=192*a^2*p*q := by ring
theorem dr (l : ℝ) : (-1/3)*(-2/3+2+1+3-4-3*l)=l-4/9 := by ring
-- Positive roots a, a+d and heavy signed root N+d. Polynomial coefficients.
theorem cubic (x m N u v : ℝ) :
  x*((x*(x-N)-v^2)) - m*(m*(x-N)+u*v) - u*(m*v+x*u) =
    (x^2-m^2)*(x-N)-x*(u^2+v^2)-2*m*u*v := by ring
theorem split (x m N a d U : ℝ)
    (h : a*(a+d)*(N+d)=m^2*N) (k : U=d*(N+d)+a*(a+d)-m^2) :
    (x-a)*(x+a+d)*(x-N-d)=(x^2-m^2)*(x-N)-x*U := by rw [k]; linear_combination h
theorem inverseGap (m N a d U : ℝ)
    (h : a*(a+d)*(N+d)=m^2*N) (k : U=d*(N+d)+a*(a+d)-m^2) :
    U*(N+d)=d*((N+d)^2-m^2) := by rw [k]; linear_combination h
theorem cubicCost (v y N d : ℝ) (h : y^2*v^2=2*N*d) :
    v^2*y^2*N^2=2*d*N^3 := by linear_combination N^2*h
theorem contact (x : ℝ) : x*(2*x^2-x^4)-x= -x*(x-1)^2*(x+1)^2 := by ring
theorem softer (x : ℝ) : x^5*(3-2*x^2)-x= -x*(x-1)^2*(x+1)^2*(2*x^2+1) := by ring
theorem shell (t : ℝ) : (72*t^2-384*t^3+600*t^4)-(4*t-6*t^2)^2 =
    t^2*(56-336*t+564*t^2) := by ring
theorem pulse (x z : ℝ) (h : z^2=4-2*x^4) :
    (x^2*z)^2/2+(1-x^4)^2=1 := by linear_combination x^4/2*h
theorem pair (u v a b : ℝ) (h : u^2+v^2+a^2+b^2=1) :
    (u*a+v*b)^2+(v*a-u*b)^2=(u^2+v^2)*(1-(u^2+v^2)) := by
  linear_combination (u^2+v^2)*h
theorem temperatureTwin (A T S r : ℝ) : (A*r)*T*S=A*(r*T)*S := by ring
theorem phaseTwin (freq dt q : ℝ) : freq*(q*dt)=(q*freq)*dt := by ring
theorem waveTwin (k l q : ℝ) : k*(q*l)=(q*k)*l := by ring
end Response
#print axioms Response.ffs
#print axioms Response.ffv
#print axioms Response.linked
#print axioms Response.noScale
#print axioms Response.primitiveDiff
#print axioms Response.tail
#print axioms Response.commonScale
#print axioms Response.smallStep
#print axioms Response.contrast
#print axioms Response.minimax
#print axioms Response.tight
#print axioms Response.oneCalibration
#print axioms Response.bubble
#print axioms Response.dr
#print axioms Response.cubic
#print axioms Response.split
#print axioms Response.inverseGap
#print axioms Response.cubicCost
#print axioms Response.contact
#print axioms Response.softer
#print axioms Response.shell
#print axioms Response.pulse
#print axioms Response.pair
#print axioms Response.temperatureTwin
#print axioms Response.phaseTwin
#print axioms Response.waveTwin
