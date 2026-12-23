import Mathlib
namespace L458

theorem gap (x n e : ℝ) (h : e^2=n^2+x^2) :
    (n-e)*(-n-e)-x^2=0 := by nlinarith

theorem angular (c s a b : ℝ) :
    (s*a+c*b)^2+(c*a-s*b)^2=(c^2+s^2)*(a^2+b^2) := by ring

theorem spinMix (c s a b : ℝ) :
    2*(s*a+c*b)^2=(c^2+s^2)*(a^2+b^2)-(c^2-s^2)*(a^2-b^2)+4*c*s*a*b := by ring

theorem completeness (z : ℝ) : (2-z)/25+(3+z)/25=1/5 := by ring
theorem forbidden (s q : ℝ) (h : s*q=2) : 2-s*q=0 := by linarith
theorem energyWeight (a b v : ℝ) : (a*v+v*b)/2=(a+b)*v/2 := by ring

theorem bandSum (a b c : ℝ) :
    ((a+b)^2*(1-c)+(a-b)^2*(1+c))/2=a^2+b^2-2*a*b*c := by ring

theorem total (y : ℝ) :
    2/25*(5+2*y-2*(2-y))/4+3/25*(10+2*y+2*(3+y))/4=1/2+y/5 := by ring

theorem recoil (m d : ℝ) : (m+d)^2-m^2=2*m*d+d^2 := by ring

theorem massBalance (n x w e : ℝ) (h : 2*w*e=n^2) (he : e^2=n^2+x^2) :
    2*(w+e)*e=3*n^2+2*x^2 := by linear_combination h+2*he

theorem exchange (k d : ℝ) : k^2=(k-d)*(k+d)+d^2 := by ring

theorem ghost (l : ℝ) (h : l≠0) : (-l/2)^2 + l*(-l/2)<0 := by
  nlinarith [sq_pos_of_ne_zero h]

theorem contact (x y a b h u v : ℝ) :
    a*(x-u*h)^2+b*(y-v*h)^2=
    a*x^2+b*y^2-2*h*(a*u*x+b*v*y)+(a*u^2+b*v^2)*h^2 := by ring

theorem eliminate (x y a b u v : ℝ) :
    (a*u^2+b*v^2)*(a*x^2+b*y^2)-(a*u*x+b*v*y)^2=a*b*(v*x-u*y)^2 := by ring

theorem flat (x y a b : ℝ) (ha : 0<a) (hb : 0<b) (h : a*x^2+b*y^2=0) :
    x=0 ∧ y=0 := by
  have hx : 0 ≤ a*x^2 := mul_nonneg ha.le (sq_nonneg x)
  have hy : 0 ≤ b*y^2 := mul_nonneg hb.le (sq_nonneg y)
  constructor
  · exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (show a*x^2=0 by linarith)).resolve_left ha.ne')
  · exact sq_eq_zero_iff.mp ((mul_eq_zero.mp (show b*y^2=0 by linarith)).resolve_left hb.ne')

theorem kernel (z a b u v : ℝ) :
    u*a*(z+b)+v*b*(z+a)=(u*a+v*b)*z+(u+v)*a*b := by ring

theorem poles (z a b u v : ℝ) :
    let A := u*a+v*b
    let C := u+v
    C*A^2*(z+a)*(z+b)=(C*A*z+A^2)*(A*z+C*a*b)+u*v*(b-a)^2*A*z := by
  dsimp
  ring

theorem variance (a b u v : ℝ) :
    (u+v)*(u*a^2+v*b^2)-(u*a+v*b)^2=u*v*(b-a)^2 := by ring

theorem below (a b u v : ℝ) (ha : 0<a) (h : a<b) (hu : 0<u) :
    a*(u*a+v*b)<(u+v)*a*b := by
  nlinarith [mul_pos (mul_pos ha hu) (sub_pos.mpr h)]

theorem above (a b u v : ℝ) (hb : 0<b) (h : a<b) (hv : 0<v) :
    (u+v)*a*b<b*(u*a+v*b) := by
  nlinarith [mul_pos (mul_pos hb hv) (sub_pos.mpr h)]

theorem fp : (1-1/3:ℝ)/(1-1/2)=4/3 := by norm_num

theorem scale (w a b : ℝ) :
    w*a^2+(1-w)*b^2-(w*a+(1-w)*b)^2=w*(1-w)*(a-b)^2 := by ring

theorem dispersion (a k : ℝ) : (a+k)^2-(a-k)^2=4*a*k := by ring
theorem rival (a b x : ℝ) : (x-a)*(x-b) = x^2-(a+b)*x+a*b := by ring
theorem clock (a b d : ℝ) (h : a≠0) : (b/a)*(a*d)=b*d := by field_simp <;> ring
theorem margin (d b s : ℝ) (hd : 8/100≤d) (hb : b≤5/1000) (hs : s≤1/100) :
    2*b+6*s<d := by linarith

end L458
#print axioms L458.gap
#print axioms L458.angular
#print axioms L458.spinMix
#print axioms L458.completeness
#print axioms L458.forbidden
#print axioms L458.energyWeight
#print axioms L458.bandSum
#print axioms L458.total
#print axioms L458.recoil
#print axioms L458.massBalance
#print axioms L458.exchange
#print axioms L458.ghost
#print axioms L458.contact
#print axioms L458.eliminate
#print axioms L458.flat
#print axioms L458.kernel
#print axioms L458.poles
#print axioms L458.variance
#print axioms L458.below
#print axioms L458.above
#print axioms L458.fp
#print axioms L458.scale
#print axioms L458.dispersion
#print axioms L458.rival
#print axioms L458.clock
#print axioms L458.margin
