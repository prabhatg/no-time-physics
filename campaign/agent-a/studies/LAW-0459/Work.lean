import Mathlib
namespace L459

theorem torque (a b : ℝ) : (a-b)+(b-a)=0 := by ring
theorem release (a b x y h t : ℝ) :
    a*((x+t)-(h+t))^2+b*((y+t)-(h+t))^2=a*(x-h)^2+b*(y-h)^2 := by ring

theorem nullspace (a b x y h : ℝ) (ha : 0<a) (hb : 0<b)
    (hz : a*(x-h)^2+b*(y-h)^2=0) : x=h ∧ y=h := by
  have hp := mul_nonneg ha.le (sq_nonneg (x-h))
  have hq := mul_nonneg hb.le (sq_nonneg (y-h))
  constructor
  · exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp
      (show a*(x-h)^2=0 by linarith)).resolve_left ha.ne'))
  · exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp
      (show b*(y-h)^2=0 by linarith)).resolve_left hb.ne'))

theorem kineticFreedom (v k : ℝ) (hv : 0<v) (hk : 0<k) : k/v ≠ k/(2*v) := by
  intro h
  field_simp at h
  linarith

theorem skew (a b c : ℝ) : a^2+b^2+c^2=0 → a=0 ∧ b=0 ∧ c=0 := by
  intro h
  exact ⟨sq_eq_zero_iff.mp (by nlinarith [sq_nonneg b, sq_nonneg c]),
    sq_eq_zero_iff.mp (by nlinarith [sq_nonneg a, sq_nonneg c]),
    sq_eq_zero_iff.mp (by nlinarith [sq_nonneg a, sq_nonneg b])⟩

theorem virial (u v w : ℝ) (h : u-v+3*w=0) : (-u+v-3*w)/3=0 := by linarith
theorem dilation (v w : ℝ) (hv : v>0) (hw : 0≤w) : 2*v+6*w>0 := by linarith
theorem shear (a b : ℝ) : a*(1+2*b)-b*(1+a+b)=(a-b)*(1+b) := by ring

theorem radial (a b s : ℝ) (h : 5*a=2*s) (hb : b=a-s) :
    b= -3*s/5 := by linarith

theorem inertia (m i d e t : ℝ) (hi : 3*i=2*(e+t)) (ht : 4*m*t=9*d) :
    6*m*i=4*m*e+9*d := by linear_combination 2*m*hi+ht

theorem splitting (j : ℝ) :
    ((j+1)*(j+2)-j*(j+1))/2=j+1 := by ring

theorem matching (s m a j d da dj dd f i : ℝ)
    (h : 4*m^2*f=4*m^2*da+(a-2*j+d)+s*(da-2*dj+dd))
    (g : 4*m*i*j= -8*m^2*f+3*d+2*s*dd) :
    d=(8*m^2+2*s)*da+2*a-4*j-4*s*dj+4*m*i*j := by
  linear_combination 2*h-g

theorem slope (m i d a : ℝ) (h : d=8*m^2*a+2*m*i) (hm : 0 < m) (hd : d < 0) :
    4*m*a+i < 0 := by
  by_contra hn
  have hp := mul_nonneg hm.le (le_of_not_gt hn)
  nlinarith

theorem interval (a b c d m i x y : ℝ)
    (h : a=b-c+4*m*i*x) (k : d=c+4*m*i*y) : a+d=b+4*m*i*(x+y) := by linarith

theorem sameCalibration (q u : ℝ) : q=0 → q*u=0 := by intro h; rw [h,zero_mul]
theorem improvement (m q u : ℝ) (hm : m≠0) (hq : q≠0) (hu : u≠0) :
    -4*m*q*u≠0 := by exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hm) hq) hu

theorem cusp (m i a b u : ℝ) (ha : 2*a=m*u) (hb : 4*i*b= -u) :
    a= -2*m*i*b := by linear_combination ha/2 + m*hb/2

theorem work (a u v : ℝ) (h : u=4*a) (k : v= -2*a) : u-v=6*a := by linarith
theorem angularAverage (a b c : ℝ) :
    (3*a-(a+b+c))+(3*b-(a+b+c))+(3*c-(a+b+c))=0 := by ring

theorem flux (u p c r w : ℝ) (h : r^3*u=24*c) (k : 3*p=8*c*w^4) :
    9*p=w^4*r^3*u := by linear_combination 3*k-w^4*h

theorem noMonopole (g k : ℝ) : k≠0 → g*k^2/k^2=g := by
  intro h
  field_simp

theorem margin (d b s : ℝ) (hd : 1/10≤d) (hb : b≤1/100) (hs : s≤1/100) :
    2*b+6*s<d := by linarith

end L459
#print axioms L459.torque
#print axioms L459.release
#print axioms L459.nullspace
#print axioms L459.kineticFreedom
#print axioms L459.skew
#print axioms L459.virial
#print axioms L459.dilation
#print axioms L459.shear
#print axioms L459.radial
#print axioms L459.inertia
#print axioms L459.splitting
#print axioms L459.matching
#print axioms L459.slope
#print axioms L459.interval
#print axioms L459.sameCalibration
#print axioms L459.improvement
#print axioms L459.cusp
#print axioms L459.work
#print axioms L459.angularAverage
#print axioms L459.flux
#print axioms L459.noMonopole
#print axioms L459.margin
