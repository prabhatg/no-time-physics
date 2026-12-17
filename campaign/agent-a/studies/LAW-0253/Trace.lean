import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Trace
theorem energy (a r b k f h u v heat grad : ℝ) :
  a*(4*u*v*(r+b) - 6*(h+u*v)*k*r-heat+heat-(h+u*v)*(4*b-f)) +
  v*(-grad-u*a*(r*(4-6*k)+f)-3*h*v)+grad*v =
  -3*h*(v^2+a*(2*r*k+(4*b-f)/3)) := by ring

theorem entropy (b j f heat : ℝ) :
   (heat-j*(4*b-f))+3*j*((4*b-f)/3) = heat := by ring

theorem localMinimum (q B β t : ℝ) (h : q+(β+B*q)*t=0) :
   (β+B*q)*(1+B*t)=β := by linear_combination B*h

theorem screened (q B β t : ℝ) (hb : 0<β) (ht : 0<B*t)
    (h : q+(β+B*q)*t=0) : 0<β+B*q ∧ β+B*q<β := by
  have g := localMinimum q B β t h
  have p : 0<β+B*q := by
    by_contra! hh
    nlinarith [mul_nonpos_of_nonpos_of_nonneg hh (show 0≤1+B*t by linarith)]
  exact ⟨p,by nlinarith [mul_pos p ht]⟩

theorem bathStiffness (u B a f b fp : ℝ) :
  (B+4*u^2)*a*f-u^2*a*fp*(4*b-f) =
  a*(B*f+u^2*(4*f-(4*b-f)*fp)) := by ring

theorem movingCenter (β B f g : ℝ) :
   (-β*f)*(1+B*g)-(-β*g)*(1+B*f) = β*(g-f) := by ring

theorem clockGauge (j h u v a B : ℝ) (hj : j=h+u*v) :
  j^2-u*v*j+a+B*v^2=h*j+a+B*v^2 := by rw [hj]; ring

theorem quadratures (q v a c s : ℝ) :
   (-s*q+c*v-c*v-s*a = -s*(q+a)) ∧
   (c*q+s*v-s*v+c*a = c*(q+a)) := by constructor <;> ring

theorem phasor (c s q v : ℝ) (unit : c^2+s^2=1) :
   (c*q-s*v)^2+(s*q+c*v)^2=q^2+v^2 := by linear_combination (q^2+v^2)*unit

theorem hillEnergy (y p g : ℝ) :
   32*p*(y^3*(1-y^4)/4-g*p)-8*(1-y^4)*y^3*p = -32*g*p^2 := by ring

theorem angle (e sn cs w g : ℝ) (unit : sn^2+cs^2=1) :
   (-e*sn*w)*(-e*sn) + (e*cs)*(e*cs*w-g*e*sn) =
      e^2*(w-g*cs*sn) := by linear_combination e^2*w*unit

theorem wronskian (a b c d m g : ℝ) :
  b*d+a*(-m*c-g*d)-d*b-c*(-m*a-g*b) = -g*(a*d-b*c) := by ring

theorem modeRoot (a b c d x : ℝ) (det : a*d-b*c=1) :
   (x-a)*(x-d)-b*c = x^2-(a+d)*x+1 := by linear_combination det

theorem coneStep (a b c d x y r : ℝ) (ha : 1.80≤a) (hb : 0.69≤b)
    (hc : 1.35≤c) (hd : 1.05≤d) (hx : r≤x) (hy : r≤y) (hr : 0≤r) :
    2.4*r ≤ a*x+b*y ∧ 2.4*r ≤ c*x+d*y := by
  have px : 0≤x := by linarith
  have py : 0≤y := by linarith
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right ha px,mul_le_mul_of_nonneg_right hb py]
  · nlinarith [mul_le_mul_of_nonneg_right hc px,mul_le_mul_of_nonneg_right hd py]

theorem repeated (r : ℕ → ℝ) (h : ∀ i, 2.4*r i ≤ r (i+1)) (n : ℕ) :
    2.4^n*r 0 ≤ r n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    nlinarith [h n]

theorem shift (p s t : ℝ) :
   (p*t)*s-(s*t)*p=0 := by ring
theorem shiftedEnergy (v q h : ℝ) :
   v^2+q^2+3*h*v*q = (v+3*h*q/2)^2+(1-9*h^2/4)*q^2 := by ring
theorem sharedSpeed (x t a : ℝ) : (a*x)^2-(a*t)^2=a^2*(x^2-t^2) := by ring
#print axioms energy
#print axioms entropy
#print axioms localMinimum
#print axioms screened
#print axioms bathStiffness
#print axioms movingCenter
#print axioms clockGauge
#print axioms quadratures
#print axioms phasor
#print axioms hillEnergy
#print axioms angle
#print axioms wronskian
#print axioms modeRoot
#print axioms coneStep
#print axioms repeated
#print axioms shift
#print axioms shiftedEnergy
#print axioms sharedSpeed
end Trace
