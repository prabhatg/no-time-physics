import Mathlib
namespace N354
noncomputable section
-- Normalize a,b by 48 pi/s^2, j by 4 pi/s. u = pair velocity.
def sa (u : ℝ) := 2/5*u^5
def fa (u : ℝ) := u^3-2/5*u^5
def sb (u : ℝ) := u*(1-u^2)^2
def fb (u : ℝ) := (1-u^2)*u^3
def sj (u : ℝ) := u^3/3
def fj (u : ℝ) := u-u^3/3
def f (u : ℝ) := u*(15-35*u^2+21*u^4)
def h (u : ℝ) := u^3*(5-4*u^2)
theorem scalar (u : ℝ) : 15*(sa u+sb u-sj u)=f u := by
  unfold sa sb sj f
  ring
theorem dirac (u : ℝ) : 15*(fa u+fb u-fj u)= -f u := by
  unfold fa fb fj f
  ring
theorem balance (u : ℝ) : sa u+fa u+sb u+fb u=sj u+fj u := by
  unfold sa fa sb fb sj fj
  ring
theorem onlyF : 10*(fa 1+fb 1)=9*fj 1 := by norm_num [fa,fb,fj]
theorem gapPoly (u : ℝ) : 15-35*u^2+21*u^4=21*(u^2-5/6)^2+5/12 := by ring
theorem fpos (u : ℝ) (hu : 0<u) : 0<f u := by
  unfold f
  rw [gapPoly]
  positivity
theorem hpos (u : ℝ) (hu : 0<u) (b : u ≤ 1) : 0<h u := by
  unfold h
  exact mul_pos (by positivity) (by nlinarith)
theorem derivS (u d : ℝ) (e : 2*u*d=1-u^2) :
    15*(sa u+2/3*(2*u^4*d)-sj u)=h u := by
  unfold sa sj h
  linear_combination 10*u^3*e
theorem derivF (u d : ℝ) (e : 2*u*d=1-u^2) :
    15*(fa u+2/3*((3*u^2-2*u^4)*d)-fj u)= -h u := by
  unfold fa fj h
  linear_combination (15*u-10*u^3)*e
theorem expansionF (u z : ℝ) (e : z=1-u^2) :
    f u=u*(1-7*z+21*z^2) := by rw [e]; unfold f; ring
theorem expansionH (u z : ℝ) (e : z=1-u^2) :
    h u=u*(1-z)*(1+4*z) := by rw [e]; unfold h; ring
theorem coeffF (z : ℝ) :
    (1-z/2-z^2/8)*(1-7*z+21*z^2)=1-15*z/2+195*z^2/8-77*z^3/8-21*z^4/8 := by ring
theorem coeffH (z : ℝ) :
    (1-z/2-z^2/8)*(1-z)*(1+4*z)=1+5*z/2-45*z^2/8+13*z^3/8+z^4/2 := by ring
theorem supertrace (n m v a b c d : ℝ) (e0 : n=0) (e1 : m=0) (e2 : v=0) :
    a*n+b*m+c*v+d=d := by rw [e0,e1,e2];ring
theorem sumF (q p : ℝ) (hp : 0<p) :
    -(16*(195/8)*q)/(60*p)= -104*p*(q/(16*p^2)) := by field_simp;ring
theorem sumH (q p : ℝ) (hp : 0<p) :
    -(16*(-45/8)*q)/15=96*p^2*(q/(16*p^2)) := by field_simp;ring
theorem endterm (s a da j : ℝ) :
    s*(a+2*s*da/3-j)=2/3*(2*s*a+s^2*da)-s*(a/3+j) := by ring
theorem cancelTail (a b x y t : ℝ) (e : a ≠ b) :
    (a*(x+b*t)-b*(x+a*t))/(a-b)+y=x+y := by
  have h0 : a-b ≠ 0 := sub_ne_zero.mpr e
  field_simp
  ring
theorem ward (w k s : ℝ) (e : s=w^2-k^2) : w*k^2-k*(w*k)=0 ∧
    w*(w*k)-k*(s+k^2)=0 := by rw [e]; constructor <;> ring
theorem variance (a b u : ℝ) (ha : 0≤a) (hb : 0≤b) :
    0 ≤ (2*a+b)*u^2/3 := by positivity
theorem connected (x y a b c d : ℝ) :
    (x+c-(a+c))*(y+d-(b+d))=(x-a)*(y-b) := by ring
theorem gauss (x y s u : ℝ) :
    x*(s+u)+y*u=x*s+(x+y)*u := by ring
theorem separate (a b s u : ℝ) (e : a ≤ b) (hs : 0 ≤ s) :
    Real.exp (-(b*s+(b+a)*u)) ≤ Real.exp (-(a*s+(a+b)*u)) := by
  rw [Real.exp_le_exp]
  nlinarith
theorem fall (v w : ℝ) (e : 8^3*w ≤ 2^3*v) : 64*w ≤ v := by linarith
theorem anisotropic (v w : ℝ) (e : 5^3*w ≤ 2^3*v) : 125*w ≤ 8*v := by linarith
theorem corr (v w c : ℝ) (e : (5^3*c)^2 ≤ (2^3*v)*(8^3*w)) :
    125^2*c^2 ≤ 64^2*(v*w) := by linarith
theorem whiteFail (v w : ℝ) (h : 0<v) (e : 16*w=v) : v < 64*w := by linarith
theorem whiteMix (v w z : ℝ) (e : w=z/16+(v-z)/64) :
    3*z=64*w-v := by linarith
theorem stiff (v c : ℝ) : (v^2/2+c)+(v^2/2-c)=v^2 := by ring
theorem focus (u z t : ℝ) :
    u*z+t/2+u*(-z+t/2)=(1+u)*t/2 := by ring
theorem ratio (u a b : ℝ) (hu : 0 ≤ u) (ha : 0<a) :
    ((1+u)^2*3*b/4)/((1+u)^2*a)=3*b/(4*a) := by
  have hp : 0 < 1+u := by linarith
  field_simp
  ring
theorem shot (n p q m : ℝ) :
    n*p*(q-m^2)+n*p*(1-p)*m^2=n*p*(q-m^2*p) := by ring
theorem conserved (r p dr : ℝ) (e : dr=3*(r+p)) (h0 : r+p=0) :
    dr=0 := by linarith
-- Trace and shear eigenvalues of the isotropic rest-frame map.
theorem isotropic (dij tij tr c d : ℝ) :
    c*tij+d*dij*tr = c*(tij-dij*tr/3)+(c+3*d)*dij*tr/3 := by ring
theorem traceFree (x y z : ℝ) :
    x-(x+y+z)/3+(y-(x+y+z)/3)+(z-(x+y+z)/3)=0 := by ring
theorem projector (w k s : ℝ) (hs : 0<s) (e : s=w^2-k^2) :
    w^2/s-1=k^2/s := by field_simp;linarith
theorem energy00 (k s A B : ℝ) :
    A*((k^2/s)^2-(k^2/s)^2/3)+B*(k^2/s)^2/3 =
    k^4/s^2*((2*A+B)/3) := by ring
theorem localWhite (a t : ℝ) (ht : 0<t) (e : t*a=0) : a=0 :=
  (mul_eq_zero.mp e).resolve_left ht.ne'
theorem shift (m q d : ℝ) :
    q+2*d*m+d^2-(m+d)^2=q-m^2 := by ring
theorem oddLimit (Z p : ℝ) :
    6/p^2*(Z-Z/2^5)=93*Z/(16*p^2) := by ring
theorem tailCoeffs (j : ℝ) :
    (2*j-3)*(2*j-5)-7*(2*j)*(2*j-5)+21*(2*j)*(2*j-2)=15*(4*j^2-2*j+1) ∧
    (2*j-3)*(2*j-5)+3*(2*j)*(2*j-5)-4*(2*j)*(2*j-2)= -15*(2*j-1) := by
  constructor <;> ring
def ratioJ (j : ℝ) := 3/13*(2*j+1/(2*j-1))
theorem higher (j : ℝ) (hj : 3≤j) : 1 < ratioJ j := by
  have h0 : 0<2*j-1 := by linarith
  unfold ratioJ
  linarith [one_div_pos.mpr h0]
theorem ratioMono (j k : ℝ) (hj : 3≤j) (hk : j≤k) : ratioJ j ≤ ratioJ k := by
  have h0 : 0<2*j-1 := by linarith
  have h1 : 0<2*k-1 := by linarith
  unfold ratioJ
  apply mul_le_mul_of_nonneg_left _ (by norm_num)
  have eq : 2*k+1/(2*k-1)-(2*j+1/(2*j-1)) =
      2*(k-j)*((2*j-1)*(2*k-1)-1)/((2*j-1)*(2*k-1)) := by
    field_simp
    ring
  apply sub_nonneg.mp
  rw [eq]
  apply div_nonneg _ (by positivity)
  rw [mul_assoc]
  apply mul_nonneg (by norm_num)
  exact mul_nonneg (sub_nonneg.mpr hk) (by nlinarith)

theorem bracket (F H Z R : ℝ) (hR : 1<R) (h : R*(Z-H) ≤ Z-F) :
    Z ≤ H+(H-F)/(R-1) := by
  rw [← sub_le_iff_le_add',le_div_iff₀ (by linarith : 0<R-1)]
  nlinarith
theorem increment (a b c d : ℝ) (h1 : a≤b) (h2 : 0≤c) (h3 : d=b*c) :
    a*c≤d := by rw [h3];exact mul_le_mul_of_nonneg_right h1 h2

end
end N354
#print axioms N354.scalar
#print axioms N354.dirac
#print axioms N354.balance
#print axioms N354.onlyF
#print axioms N354.gapPoly
#print axioms N354.fpos
#print axioms N354.hpos
#print axioms N354.derivS
#print axioms N354.derivF
#print axioms N354.expansionF
#print axioms N354.expansionH
#print axioms N354.coeffF
#print axioms N354.coeffH
#print axioms N354.supertrace
#print axioms N354.sumF
#print axioms N354.sumH
#print axioms N354.endterm
#print axioms N354.cancelTail
#print axioms N354.ward
#print axioms N354.variance
#print axioms N354.connected
#print axioms N354.gauss
#print axioms N354.separate
#print axioms N354.fall
#print axioms N354.anisotropic
#print axioms N354.corr
#print axioms N354.whiteFail
#print axioms N354.whiteMix
#print axioms N354.stiff
#print axioms N354.focus
#print axioms N354.ratio
#print axioms N354.shot
#print axioms N354.conserved
#print axioms N354.isotropic
#print axioms N354.traceFree
#print axioms N354.projector
#print axioms N354.energy00
#print axioms N354.localWhite
#print axioms N354.shift
#print axioms N354.oddLimit
#print axioms N354.tailCoeffs
#print axioms N354.higher
#print axioms N354.ratioMono
#print axioms N354.bracket
#print axioms N354.increment
