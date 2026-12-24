import Mathlib
namespace L464
theorem sineDiff (u v : ℝ) : Real.sin (u+v)*Real.sin (u-v) =
    Real.sin u^2-Real.sin v^2 := by
  rw [Real.sin_add,Real.sin_sub]
  linear_combination Real.sin u^2 * Real.sin_sq_add_cos_sq v -
    Real.sin v^2 * Real.sin_sq_add_cos_sq u
theorem leg (p k : ℝ) :
    Real.sin ((-p-k)-k) = -2*Real.sin k*Real.cos (-p-k)-Real.sin p := by
  have h := Real.sin_add (-p-k) k
  rw [show -p-k+k = -p by ring, Real.sin_neg] at h
  rw [Real.sin_sub]
  linarith
theorem vectorWard (a b u v p q r s : ℝ) :
    a*b + v*r*(-2*u*s-p) + u*s*(2*v*r+q) =
    a*b-p*v*r+q*u*s := by ring
theorem transverse (a b x y u v : ℝ) (h : a=b) (p : x=0) (q : y=0) :
    (a-b)-x*u+y*v=0 := by rw [h,p,q]; ring
theorem squareWard (x y z w : ℝ) (h : x=0) (g : z=0) :
    (x*y+z*w)/4=0 := by rw [h,g]; ring
theorem parity (a b c d : ℝ) : ((-a)*b)*((-c)*d)=a*b*c*d := by ring
theorem flux (x y u v : ℝ) : ((x*y+u*v)+(x*y-u*v))/2=x*y := by ring
theorem pulse (x y z : ℝ) (q : 2*y=x+z) : (y^2-z*x)*4=(z-x)^2 := by
  linear_combination (2*y+x+z)*q
theorem quotient (k w x : ℝ) (h : w ≠ 0) (p : w*x=k) :
    w*k/(w*w)=x := by rw [←p]; field_simp <;> ring
theorem doubleGauge (a b u v : ℝ) (p : u= -b) (q : v=a) :
    (u*v+v*u)/4= -a*b/2 := by rw [p,q]; ring
theorem offshell (r : ℝ) (h : r^2=3) (p : 0<r) :
    -(4*r-6)^2/2 < 0 := by
  have u : 4*r-6 ≠ 0 := by intro a; nlinarith
  have v := sq_pos_of_ne_zero u
  linarith
theorem spinBoost (E b g S : ℝ) (h : g^2*(1-b^2)=1) (e : E≠0) (k : g≠0) :
    S/g - (b*S/E)*(-g*b*E) = g*S := by
  rw [show (b*S/E)*(-g*b*E) = -g*b^2*S by field_simp <;> ring]
  rw [sub_eq_iff_eq_add]
  apply (div_eq_iff k).mpr
  linear_combination -S*h
theorem sideways (E b S : ℝ) (e : E≠0) : -b*S+(b*S/E)*E=0 := by field_simp <;> ring
theorem commutator (x y p q c : ℝ) :
    c*y*p-c*x*q= -c*(x*q-y*p) := by ring
theorem frame (x y p q c : ℝ) :
    c*x*q-c*y*p=c*(x*q-y*p) := by ring
theorem boostedCone (r a : ℝ) :
    r^2*(1-a^2*r^2/4)-r^2*(1-a^2*r^2/16)= -3*a^2*r^4/16 := by ring
theorem weightedSpin (p q r : ℝ) (a : p^2=2) (b : q^2=1/2) (c : r^2=3/4) :
    ((r*p)^2+q^2)/3=2/3 := by rw [mul_pow,a,b,c]; norm_num
theorem collision (x : ℝ) : Real.sin (3*x)-3*Real.sin x= -4*Real.sin x^3 := by
  rw [Real.sin_three_mul]; ring
theorem spatialMismatch : (1:ℚ)-1/2-2*(1/2)= -1/2 := by norm_num
theorem timeMismatch (x y : ℝ) (a : 0<x) (b : y<1) : 4*x*(y-1)<0 :=
  mul_neg_of_pos_of_neg (by positivity) (by linarith)
theorem softPole (d m : ℝ) (h : d ≠ 0) : d*m/(2*d)=m/2 := by field_simp <;> ring
theorem hardPole (t x u y : ℝ) (a : 0<t) (b : 0<x) (c : 0<u) (d : 0<y) :
    0 < (t*u+x*y)^2-(t^2-x^2)*(u^2-y^2)/2 := by
  have id : (t*u+x*y)^2-(t^2-x^2)*(u^2-y^2)/2 =
      (t^2*u^2+x^2*y^2+t^2*y^2+x^2*u^2)/2+2*t*u*x*y := by ring
  rw [id]
  positivity
theorem forward (v w a b d : ℝ) (s : 0<v) (t : 0<w) (u : 0<a) (r : 0<b)
    (e : 2*(v+w)*d=a+b) : 0<d := by
  by_contra! h
  have g := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 2*(v+w) by positivity) h
  linarith
theorem residual (a b d n : ℝ) (h : a<b) (p : 0<d) (q : 0<n) :
    d*(a-b)*n<0 := mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg p (by linarith)) q
theorem contact (a b c : ℝ) : a*(b+0*c)=a*b := by ring
theorem ratio (a b t : ℝ) (x : b≠0) (y : t≠0) :
    (a*t)/(b*t)=a/b := by field_simp <;> ring
end L464
#print axioms L464.sineDiff
#print axioms L464.leg
#print axioms L464.vectorWard
#print axioms L464.transverse
#print axioms L464.squareWard
#print axioms L464.parity
#print axioms L464.flux
#print axioms L464.pulse
#print axioms L464.quotient
#print axioms L464.doubleGauge
#print axioms L464.offshell
#print axioms L464.spinBoost
#print axioms L464.sideways
#print axioms L464.commutator
#print axioms L464.frame
#print axioms L464.boostedCone
#print axioms L464.weightedSpin
#print axioms L464.collision
#print axioms L464.spatialMismatch
#print axioms L464.timeMismatch
#print axioms L464.softPole
#print axioms L464.hardPole
#print axioms L464.forward
#print axioms L464.residual
#print axioms L464.contact
#print axioms L464.ratio
