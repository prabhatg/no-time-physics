import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace LocalTest
-- One complex coefficient g and complex scalar z. Real and imaginary
-- parts of the F component are g*z in the chosen field basis.
theorem normProduct (a b x y : ℝ) :
    (a*x-b*y)^2+(b*x+a*y)^2=(a^2+b^2)*(x^2+y^2) := by ring
theorem quartic (a b s t x y : ℝ) :
    ((a*s-b*t)*x-(b*s+a*t)*y)^2+((b*s+a*t)*x+(a*s-b*t)*y)^2 =
    (a^2+b^2)*(s^2+t^2)*(x^2+y^2) := by rw [normProduct,normProduct]
theorem forced (k a b : ℝ)
    (eq : ∀ s t x y : ℝ, ((a*s-b*t)*x-(b*s+a*t)*y)^2+
      ((b*s+a*t)*x+(a*s-b*t)*y)^2=k*(s^2+t^2)*(x^2+y^2)) :
    k=a^2+b^2 := by
  have h := eq 1 0 1 0
  rw [quartic] at h
  linarith
theorem offDiag (m n u x y : ℝ) :
  (m*x+u*y)^2+(u*x+n*y)^2 =
    (m^2+u^2)*x^2+(n^2+u^2)*y^2+2*(m+n)*u*x*y := by ring
-- K_S=S*−T. K=0 and both first derivatives vanish on complex conjugate slice.
theorem shift (s t : ℝ) :
    (s^2+t^2)+(s^2+(-t)^2)-2*(s*s-t*(-t))=0 := by ring
-- m is a supersymmetric mass, h its B shift. Traces in complex units.
theorem split (a b h m : ℝ) :
    (a+m^2)^2+(b+m^2)^2+2*(h*m)^2-2*m^4 =
    a^2+b^2+2*(a+b+h^2)*m^2 := by ring
theorem positive (a b h : ℝ) (ha : 0≤a) (hb : 0≤b) :
    a+b+h^2=0 ↔ a=0 ∧ b=0 ∧ h=0 := by
  constructor
  · intro e
    have z : h^2=0 := by nlinarith [sq_nonneg h]
    exact ⟨by linarith, by linarith, by nlinarith⟩
  · rintro ⟨rfl,rfl,rfl⟩
    ring
-- A nonzero SUSY breaking mass forces a contact and holomorphic constraint.
def soft (c d w u : ℝ) := (1-3*c)*w^2+(1-d)*u
theorem hidden (c d r w u : ℝ) (hw : 0<w) (hu : 0<u)
    (cold : soft c d w 0=0) (hot : soft c d w u=0) (bil : (r-1)*w=0) :
    3*c=1 ∧ d=1 ∧ r=1 := by
  unfold soft at cold hot
  have i : 1-3*c=0 := (mul_eq_zero.mp (show (1-3*c)*w^2=0 by linarith)).resolve_right (by positivity)
  have j : 1-d=0 := (mul_eq_zero.mp (show (1-d)*u=0 by linarith)).resolve_right hu.ne'
  exact ⟨by linarith,by linarith,sub_eq_zero.mp ((mul_eq_zero.mp bil).resolve_right hw.ne')⟩
theorem tadpole (w v F : ℝ) : w*F-3*w*F+2*v*w*F = 2*(v-1)*w*F := by ring
-- Minimal gravity mediation. Compare w to the light fermion mass.
theorem dark (w m k R : ℝ) (hm : 0<m) (hk : 0<k)
    (budget : k*w^2≤R) (large : R<k*m^2) : w<m := by
  have e := lt_of_le_of_lt budget large
  have f := lt_of_mul_lt_mul_left e hk.le
  nlinarith
-- Gauge dual inequalities, with 2*pi absorbed into logs.
theorem gauge (t q u h Q U D L E A I W G x y : ℝ)
    (meet : 2*x+4*y=q+21*Q-6*U+0*D+3*L-6*E+A+4*I+16*W+8*G+0*t)
    (hx : 5<x) (hy : 5<y) (a : Q≤h) (b : u≤U) (c : L≤h) (d : u≤E)
    (e : A≤h) (f : I≤h) (g : W≤h) (j : G≤h) :
    30-q+12*u < 53*h := by linarith
-- Torsion contour and two independent dilations.
theorem pole (m f l c Q : ℝ) (hm : m*f=Q) (hl : m*l=c) :
    l*Q=c*f := by rw [←hm,←hl];ring
theorem dilation (x y b : ℝ) (hb : 0<b) :
    x*b*(y/b)=x*y := by field_simp; ring
end LocalTest
#print axioms LocalTest.normProduct
#print axioms LocalTest.quartic
#print axioms LocalTest.forced
#print axioms LocalTest.offDiag
#print axioms LocalTest.shift
#print axioms LocalTest.split
#print axioms LocalTest.positive
#print axioms LocalTest.hidden
#print axioms LocalTest.tadpole
#print axioms LocalTest.dark
#print axioms LocalTest.gauge
#print axioms LocalTest.pole
#print axioms LocalTest.dilation
namespace LocalTest
-- Project the three one-loop inverse-coupling equations onto (-10,6,16).
-- Every logarithm below has already been divided by 2 pi.
theorem projection (x1 x2 x3 t d u q l a b c j e h i w g : ℝ) :
 -10*(x1-56/5*t+2/5*d+16/5*u+2/5*q+3/5*l+
        1/10*a+4/5*b+1/5*c+3/10*j+3/5*e+1/10*h+2/5*i)
 +6*(x2-8*t+6*q+l+3/2*a+1/2*j+1/6*h+2/3*i+4/3*w)
 +16*(x3-4*t+d+2*u+4*q+a+1/2*b+1/2*c+2*g) =
 -10*x1+6*x2+16*x3+12*d+96*q+24*a+6*c-6*e+8*w+32*g := by ring
theorem productFloor (x y base d q a c e w g k t jump : ℝ)
    (meet : -4*x+16*y=base+12*d+96*q+24*a+6*c-6*e+8*w+32*g+jump)
    (edge : 5<y) (gap : -(1/4)<y-x)
    (hd : d≤t) (ha : a≤t) (hc : c≤t) (he : 0≤e)
    (hw : w≤k) (hg : g≤k) (hk : 0≤k) :
    59-base-42*t-jump < 96*(q+k) := by linarith
theorem loopCost (q g p k r : ℝ)
    (hp : 0<p) (hk : 0<k) (bound : p<q*g) (budget : k*p^2>r) :
    k*q^2*g^2>r := by
  have h : p^2 < (q*g)^2 := by nlinarith
  rw [mul_assoc,←mul_pow]
  exact lt_trans budget (mul_lt_mul_of_pos_left h hk)
end LocalTest
#print axioms LocalTest.projection
#print axioms LocalTest.productFloor
#print axioms LocalTest.loopCost
