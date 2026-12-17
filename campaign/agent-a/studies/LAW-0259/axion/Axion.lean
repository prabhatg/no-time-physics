import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Axion

-- Translation of a one-sector stellar limit at fixed color anomaly.
theorem copyPole (a b f x : ℝ) (hf : 0 < f) (ha : a^2*f^2=x)
    (hb : b^2*f^2=2*x) : b^2=2*a^2 := by
  have h : (b^2-2*a^2)*f^2=0 := by linear_combination hb-2*ha
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by positivity))

theorem dephased (a b p q e : ℝ) (ha : 0 < a) (hm : b^2=2*a^2)
    (hp : p*a^4=e) (hq : q*b^4=e) : 4*q=p := by
  have h : (4*q-p)*a^4=0 := by
    linear_combination hq-hp-q*(b^2+2*a^2)*hm
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by positivity))

theorem dense (n d x y u v : ℝ) (hu : 2*x*u=y)
    (hv : (2*x-n*d)*v=y) : 2*x*(v-u)=n*d*v := by
  linear_combination hv-hu

theorem stableSign (k u y : ℝ) (hk : 0<k) (hy : 0<y) (h : k*u= -y) :
    u<0 := by nlinarith

theorem pressureNull (r p u k c : ℝ) (h : r=3*p)
    (hk : 0<k) (hu : k*u=c*(r-3*p)) : u=0 := by
  rw [h, sub_self, mul_zero] at hu
  exact (mul_eq_zero.mp hu).resolve_left hk.ne'

-- CM angle z and speed b.  u is the Mandelstam difference s minus mπ².
theorem pionSum (u b z : ℝ) :
    u^2+(-u*(1+b*z)/2)^2+(-u*(1-b*z)/2)^2 =
    u^2*(3/2+b^2*z^2/2) := by ring

theorem angular (b : ℝ) (hb : b^2≤1) :
    3/2+b^2/6≤5/3 := by linarith

theorem suppress (b r : ℝ) (hb : 0≤b) (h : r≤1) :
    b*r≤b := by nlinarith

-- Positive detailed-balance net gain upper bound per mode.
theorem inverse (f g w : ℝ) (hf : 0≤f) (hg : 0≤g) (hw : 1≤w) :
    g*(1+f)-w*g*f ≤ g := by
  have hh := mul_nonneg (sub_nonneg.mpr hw) (mul_nonneg hg hf)
  nlinarith

theorem heat (t n z : ℝ) (hn : 0<n) (ht : 0<t)
    (hz : z=4*t*n) : 1.1*(2.701*t*n)<z := by
  nlinarith [mul_pos ht hn]

theorem nucleophobic (a b : ℝ) (h : 88*a-39*b=47) (k : 88*b-39*a=2) :
    127*(a-b)=45 := by linarith

theorem pionMismatch (q : ℝ) (h : 127*q=45) : 37*q ≠ 13 := by
  intro k
  linarith

#print axioms copyPole
#print axioms dephased
#print axioms dense
#print axioms stableSign
#print axioms pressureNull
#print axioms pionSum
#print axioms angular
#print axioms suppress
#print axioms inverse
#print axioms heat
#print axioms nucleophobic
#print axioms pionMismatch
end Axion

namespace Axion
-- R ε = Cₚ−Cₙ and ε = β f/M in the inherited spin instrument.
theorem transfer (r b f m a c p e : ℝ) (hr : r*e=c)
    (he : m*e=b*f) (hp : c= -3*a*p) : 3*m*a*p= -r*b*f := by
  linear_combination m*hr-r*he+m*hp

theorem fixedPion (p q f g a : ℝ) (ha : a ≠ 0)
    (hp : a*p*g=a*q*f) : p*g=q*f := by
  apply mul_left_cancel₀ ha
  linear_combination hp
#print axioms transfer
#print axioms fixedPion
end Axion
