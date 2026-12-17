import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Vacuum

theorem dispersion (p d : ℝ) :
    p*p - p*d + d^2/4 = (p-d/2)^2 := by ring

theorem transfer (a b c d p v : ℝ) :
    (a*(p*c)+b*(p*d)+c*((v-p)*a)+d*((v-p)*b))/2 = v*(a*c+b*d)/2 := by ring

theorem symplectic (a b c d t : ℝ) :
    a*(d+t*b)-b*(c+t*a) = a*d-b*c := by ring

theorem rotate (a b c s : ℝ) (h : c^2+s^2=1) :
    (a*c+b*s)^2+(b*c-a*s)^2 = a^2+b^2 := by
  linear_combination (a^2+b^2)*h

theorem vacuumSub (a b c d : ℝ) (h : a*d-b*c = -1) :
    (a+d)^2+(b-c)^2 = a^2+b^2+c^2+d^2-2 := by
  linear_combination 2*h

theorem purity (a b c d : ℝ) (h : a*d-b*c = -1) :
    (a^2+b^2)*(c^2+d^2) = (a*c+b*d)^2+1 := by
  linear_combination (a*d-b*c-1)*h

theorem gainSq (x y w n : ℝ) (h : x*y=w^2+1) (g : x+y=4*n+2) :
    w^2 ≤ 4*n*(n+1) := by
  have eq : 4*(4*n*(n+1)-w^2) = (x-y)^2 := by
    linear_combination 4*h - (x+y+4*n+2)*g
  nlinarith [sq_nonneg (x-y)]

theorem reciprocal (v W r : ℝ) :
    4*v/3*(-3*r*W/4)+r*v*W=0 := by ring

theorem kick (l Z r : ℝ) :
    -3*r/4*(2*l*r*Z) = -(3*Z*r^2/2)*l := by ring

theorem conservation (h K b G L : ℝ) :
    (-G-6*h*K+L)+(G-4*h*b)-L = -h*(6*K+4*b) := by ring

theorem shift (v n j R H V a : ℝ) :
    (-3*H*v-V-a*j)+a*(j-R-3*H*n) = -3*H*(v+a*n)-V-a*R := by ring

-- B = a w n - a² n²/2. Exact identity with arbitrary signed charge drain R.
theorem boundary (w n j R H V a : ℝ) :
    a*(w-a*n)*j =
      3*H*(a*w*n-a^2*n^2/2) +
      a*((-3*H*w-V-a*R)*n+w*(j-R-3*H*n)) -
      a^2*n*(j-R-3*H*n) +
      a*((3*H*w+V)*n+w*R) - 3*H*a^2*n^2/2 := by ring

theorem pressure (H P r : ℝ) (h : 0 ≤ H) (p : 0 ≤ P) :
    r-3*H*P ≤ r := by nlinarith

theorem pauli (b L f lo hi : ℝ) (hl : 0<L) (hh : hi*L ≤ f)
    (hs : lo ≤ b*L+L^3) :
    (lo+hi)*L ≤ b*L^2+L^4+f := by
  nlinarith [mul_le_mul_of_nonneg_right hs hl.le]

theorem firstHit (z d : ℝ) (hz : 0 < z)
    (h : z^4 ≤ d*z^3) : z ≤ d := by
  by_contra hh
  have hh' : 0 < z-d := sub_pos.mpr (lt_of_not_ge hh)
  have hp : 0 < (z-d)*z^3 := by positivity
  linarith

theorem twoCharges (x y m : ℝ) :
    (x+y+2*m)+(x+y-2*m)=2*(x+y) := by ring

theorem invisible (x : ℝ) :
    x + (-x) = 0 ∧ x - (-x) = 2*x := by constructor <;> ring

theorem rankBarrier (c d : ℝ) (h : c+d=1) (k : c+d= -1) : False := by linarith

theorem entropyModes (n E p g : ℝ) (h : n * (p*g) ≤ E) (hp : 0 < p*g) :
    n ≤ E/(p*g) := (le_div_iff₀ hp).mpr h

theorem noDrive (v l : ℝ) (h : v = 0) : v*l = 0 := by rw [h,zero_mul]

theorem opposed (a b c : ℝ) (s : 2*c ≤ b-a) (x : |a| < c) (y : |b| < c) : False := by
  linarith [(abs_lt.mp x).1,(abs_lt.mp y).2]

end Vacuum
#print axioms Vacuum.dispersion
#print axioms Vacuum.transfer
#print axioms Vacuum.symplectic
#print axioms Vacuum.rotate
#print axioms Vacuum.vacuumSub
#print axioms Vacuum.purity
#print axioms Vacuum.gainSq
#print axioms Vacuum.reciprocal
#print axioms Vacuum.kick
#print axioms Vacuum.conservation
#print axioms Vacuum.shift
#print axioms Vacuum.boundary
#print axioms Vacuum.pressure
#print axioms Vacuum.pauli
#print axioms Vacuum.firstHit
#print axioms Vacuum.twoCharges
#print axioms Vacuum.invisible
#print axioms Vacuum.rankBarrier
#print axioms Vacuum.entropyModes
#print axioms Vacuum.noDrive
#print axioms Vacuum.opposed
