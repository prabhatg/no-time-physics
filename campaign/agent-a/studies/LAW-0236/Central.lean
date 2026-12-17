import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Central
theorem leafSquare (e h j p : ℝ) :
 -p*e*h^2-2*p*e*h*j = -p*e*(h+j)^2+p*e*j^2 := by ring
theorem hubSquare (e h j r c : ℝ) :
 -r*e*h^2+2*r*c*e*h*j = -r*e*(h-c*j)^2+r*c^2*e*j^2 := by ring
theorem boost (s f v : ℝ) (hs : s ≠ 0) :
 -(s*v^2/2+v*f) = f^2/(2*s)-s*(v+f/s)^2/2 := by field_simp; ring
theorem jacobi (n y D X t q : ℝ) (hn : n≠0) (hy : y≠0) :
 3*n*y^3*(t^2/n^2-q^2/y^2)+2*y^2*D/n*t^2+2*(2*n*X-y*D)*q^2/3 =
 y^3/n*(3+2*D/y)*t^2-n*y*(3-(4*X-2*D*y/n)/(3*y))*q^2 := by
 field_simp
 ring
theorem clockCoincidence (k l w r : ℝ) :
 (k*w^2-k*r^2)*(l*w^2-l*r^2)= k*l*(w^2-r^2)^2 := by ring
theorem factorConvention (a b : ℝ) :
 1+3*(a/3)=1+a ∧ 3*(a/3+4*(b/12))=a+b := by constructor <;> ring
theorem link (x y z t a b : ℝ) :
 let f := x*y+x*z+y*z
 let e := x+y+z
 let u := f+t*e-a*(x*y*z+t*f)+b*t*x*y*z
 u-(1+t)*(e-a*f+b*x*y*z) = -(e+(-1-a)*f+(a+b)*x*y*z) := by
 dsimp
 ring
theorem dual (x y z w a b : ℝ) :
 let e₂ := x*y+x*z+x*w+y*z+y*w+z*w
 let e₃ := x*y*z+x*y*w+x*z*w+y*z*w
 let e₄ := x*y*z*w
 x*y*(1-z)*(1-w)+x*z*(1-y)*(1-w)+x*w*(1-y)*(1-z)+
 y*z*(1-x)*(1-w)+y*w*(1-x)*(1-z)+z*w*(1-x)*(1-y)-
 a*(x*y*z*(1-w)+x*y*w*(1-z)+x*z*w*(1-y)+y*z*w*(1-x))+b*e₄ =
 e₂+(-3-a)*e₃+(6+4*a+b)*e₄ := by dsimp; ring
theorem strain (A B d : ℝ) :
 2*(1-A*d)-(1-2*A*d+B*d^2)=1-B*d^2 := by ring
theorem dense (d B : ℝ) (hd : 0<d) (h : d<1) (he : B*d^2=1) :
 1<B ∧ 0<B*d := by
 have hs : 0<d^2 := by positivity
 have ht : d^2<1 := by nlinarith
 have hb : 1<B := by
  by_contra! hh
  nlinarith [mul_le_mul_of_nonneg_right hh hs.le]
 exact ⟨hb, mul_pos (by linarith) hd⟩
theorem tide (g r a : ℝ) (hg : 0<g) (hr : r = -2*g) (ha : a=g) :
 r<0 ∧ 0<a := by constructor <;> linarith
theorem rightEntry (p c : ℝ) (hp : p>0) (hr : 1-2*p>0) (hc : c*(1-2*p)=p) :
 -p+c*(1-4*p)/3<0 := by
 have h : 0<c := pos_of_mul_pos_left (by rw [hc]; exact hp : 0<c*(1-2*p)) hr.le
 nlinarith [mul_pos h hp]
theorem angular (a b l r k : ℝ) (hl : l>0) (hr : r<0) :
 a*k ≤ a*k-b*l ∨ a*k ≤ a*k-b*r := by
 by_cases hb : b≤0
 · left; nlinarith
 · right; nlinarith
theorem unequal (a c h : ℝ) (hc : c>0) :
 a*c≤(3+c)*(a-h) ∨ a*c≤-(3+c)*(a-(1+2*c/3)*h) := by
 by_contra! ht
 have hh : 0 < (3+c)*h-3*a := by linarith [ht.1]
 nlinarith [mul_pos (show 0<3+2*c by linarith) hh,ht.2]
theorem endpoint (x b : ℝ) :
 (b^2+x^2)-3*x^2=b^2-2*x^2 := by ring
theorem traceBound (u c T : ℝ) (hu : 0<u) (hs : u<50)
 (hc : c<9/1000) (he : 2*(T-12)<15*c*u) : T<123/8 := by nlinarith
#print axioms leafSquare
#print axioms hubSquare
#print axioms boost
#print axioms jacobi
#print axioms clockCoincidence
#print axioms factorConvention
#print axioms link
#print axioms dual
#print axioms strain
#print axioms dense
#print axioms tide
#print axioms rightEntry
#print axioms angular
#print axioms unequal
#print axioms endpoint
#print axioms traceBound
theorem denseSign (A B d : ℝ) (he : B*d^2=1) :
 d*(A+B*d)=(1+2*A*d+B*d^2)/2 := by nlinarith
theorem centerConflict (A B d : ℝ) (he : B*d^2=1) (hj : 0<1+2*A*d+B*d^2) :
 (A+B*d)*(-B*d)<0 := by
 have hp : 0<B := by
  by_contra! h
  nlinarith [mul_nonpos_of_nonpos_of_nonneg h (sq_nonneg d)]
 have hpos : 0<d*(A+B*d) := by rw [denseSign A B d he]; linarith
 nlinarith [mul_pos hp hpos]
theorem velocityMass (r x a : ℝ) (hr : 0<r) (hx : 0<x)
 (ha : 0<a) : 0 < (r+x)/(2*a) := by positivity
theorem boostedGap (d L : ℝ) (hl : 0<L) (c : ℝ) (hc : c≤0) :
 2*d*L/3 ≤ 2*(d-c)*L/3 := by nlinarith
theorem determinant (u v a b : ℝ) (hu : u<0) (hv : 0<v)
 (h : a*b=u*v) : a*b<0 := by rw [h]; exact mul_neg_of_neg_of_pos hu hv
#print axioms denseSign
#print axioms centerConflict
#print axioms velocityMass
#print axioms boostedGap
#print axioms determinant
theorem tuned (A B d : ℝ) (h : B=A^2) :
 1+2*A*d+B*d^2=(1+A*d)^2 := by rw [h]; ring
theorem divided (W X Y : ℝ) (hw : W≠0) (he : W^2*X+2*W*Y=0) :
 W*X+2*Y=0 := by
 apply (mul_eq_zero.mp (show W*(W*X+2*Y)=0 by nlinarith)).resolve_left hw
#print axioms tuned
#print axioms divided
end Central
