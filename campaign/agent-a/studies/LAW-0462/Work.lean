import Mathlib
namespace L462
set_option maxHeartbeats 1500000
def cross (a b c d e f g h : ℚ) := ((a-c)*(f-h)+(b-d)*(g-e))/2
def nextY (x a b d l u : ℚ) := 2*a-x-(4*a-b-d+l*u)/4
theorem fourStep (a b c d e f g h i j k m l p : ℚ) :
    let A := nextY e a b d l i
    let B := nextY f b c a l j
    let C := nextY g c d b l k
    let D := nextY h d a c l m
    (p-l*cross i j k m a b c d/2)-2*cross A B C D a b c d =
      p-2*cross a b c d e f g h := by
  unfold nextY cross
  ring
theorem adjoint (a b c d u v w t : ℚ) :
    cross u v w t a b c d = -(cross a b c d u v w t) := by
  unfold cross
  ring
theorem nodeSum (p q r s a b c d j k l m : ℚ) :
    (p+a+j-m)+(q+b+k-j)+(r+c+l-k)+(s+d+m-l) =
      p+q+r+s+(a+b+c+d) := by ring
def kick (a b t : ℚ) :=
  -cross ((t*a)^3) ((-t*b)^3) ((-t*a)^3) ((t*b)^3)
    (t*a) (-t*b) (-t*a) (t*b) / 2
theorem freeOrbit (a : ℚ) :
    let u := a-a/2
    let v := u-a
    let w := v-u
    let x := w-v
    let y := x-w
    let z := y-x
    (u,v,w,x,y,z) = (a/2,-a/2,-a,-a/2,a/2,a) := by
  simp only [Prod.mk.injEq]
  repeat' constructor <;> ring
theorem sixRecoil (a b : ℚ) :
    kick a b 1 + kick a b (1/2) + kick a b (-1/2) + kick a b (-1)
      + kick a b (-1/2) + kick a b (1/2) =
      9/16*(4*a*b*(a^2-b^2)) := by
  unfold kick cross
  ring
theorem phase (x : ℝ) :
    Real.sin (4*x) = 4*Real.cos x*Real.sin x*((Real.cos x)^2-(Real.sin x)^2) := by
  rw [show 4*x=2*(2*x) by ring, Real.sin_two_mul, Real.sin_two_mul, Real.cos_two_mul]
  linear_combination 4*Real.cos x*Real.sin x * (Real.sin_sq_add_cos_sq x)
theorem energy (u v h b r : ℝ) :
    (v-u)^2 + 2*h^2*b*(u+v)^2/4 = 2*h^2*r →
    (v-u)^2 = h^2*(2*r-b*(u+v)^2/2) := by
  intro H
  linarith
theorem stationary (B w f r g J : ℝ) :
    B*(w-f)^2/2-g*J*(f+r*(w-f)) =
    B*(w-f)^2/2-r*g*J*(w-f)-g*J*f := by ring
theorem contact (B w f r g J : ℝ) :
    2*B*(B*(w-f)^2/2-g*J*(f+r*(w-f))) =
    (B*(w-f)-r*g*J)^2-(r*g*J)^2-2*B*g*J*f := by ring
theorem spectrum (v u q y o : ℝ) :
    (v*q-y)*(o+u*q-y)-v*q*o=(v*q-y)*(u*q-y)-o*y := by ring
theorem equalFront (x z o : ℝ) :
    (x-z^2)^2-o^2*z^2=(x-z^2-o*z)*(x-z^2+o*z) := by ring
theorem beat (s o x : ℝ) (h : s^2=o^2+4*x) :
    (s+o)/2-(s-o)/2=o ∧ (s+o)/2*((s-o)/2)=x := by
  constructor <;> nlinarith
theorem soft (s o x : ℝ) (h : s^2=o^2+4*x) :
    (s-o)/2*(s+o)=2*x := by linarith
theorem onShell (a b y o : ℝ) (h : (a-y)*(b-y)=o*y) :
    a*(o+b-y)=a*o+o*y+y*(b-y) := by linarith
theorem weight (r t L : ℝ) (hr : 0 < r) (ht : 0 < t)
    (a : r ≤ L) (b : t ≤ L) :
    r/(1+r)+t/(1+t) ≤ 2*L/(1+L) := by
  have h : 0 < L := lt_of_lt_of_le hr a
  have ar : r/(1+r) ≤ L/(1+L) := by
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith
  have at' : t/(1+t) ≤ L/(1+L) := by
    apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
    nlinarith
  exact (add_le_add ar at').trans_eq (by ring)
theorem floorPoly (z : ℝ) (hz : 0 ≤ z) :
    9^9*z^4 ≤ (5+4*z)^9 := by
  have h : (5+4*z)^9 - 9^9*z^4 = (z-1)^2*
      (1953125+17968750*z+78984375*z^2+224000000*z^3+82395136*z^4+
       21430272*z^5+3473408*z^6+262144*z^7) := by ring
  apply sub_nonneg.mp
  rw [h]
  positivity
theorem floorValue : (18338/10000:ℚ)^2*144*(4/5)^4 < (1+4/5)^9 := by norm_num
theorem shift (a b c d : ℝ) : (b-a)+(c-b)+(d-c)+(a-d)=0 := by ring
theorem cost (a b : ℝ) : (a+b)^2 ≤ 2*(a^2+b^2) := by nlinarith [sq_nonneg (a-b)]
end L462
#print axioms L462.fourStep
#print axioms L462.adjoint
#print axioms L462.nodeSum
#print axioms L462.freeOrbit
#print axioms L462.sixRecoil
#print axioms L462.phase
#print axioms L462.energy
#print axioms L462.stationary
#print axioms L462.contact
#print axioms L462.spectrum
#print axioms L462.equalFront
#print axioms L462.beat
#print axioms L462.soft
#print axioms L462.onShell
#print axioms L462.weight
#print axioms L462.floorPoly
#print axioms L462.floorValue
#print axioms L462.shift
#print axioms L462.cost
