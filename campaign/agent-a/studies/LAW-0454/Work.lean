import Mathlib

namespace L454

theorem curvature (l r s : ℝ) (h : l*r = -s^2) : -4*l*r=(2*s)^2 := by
  linear_combination -4*h

theorem split (l r m : ℝ) (h : m=2*(l+r)) :
    m^2-16*l*r=4*(l-r)^2 := by rw [h]; ring

theorem reciprocal (s x : ℝ) (hx : 0 < x) :
    (s*x)*(-s/x)= -s^2 := by field_simp; ring

theorem invisible (l r a b : ℝ) (h : a*b=1) :
    (l*a)*(r*b)=l*r := by linear_combination l*r*h

theorem spectrum (l r s x : ℝ) (hs : 0 < s) (h : l*r= -s^2) :
    x^2 ≠ l*r := by rw [h]; nlinarith [sq_nonneg x]

theorem adjoint (l r a b : ℝ) (hl : 0 < l) (hr : r < 0) (ha : 0 < a)
    (hb : 0 < b) : a*r ≠ b*l := by
  exact ne_of_lt (lt_trans (mul_neg_of_pos_of_neg ha hr) (mul_pos hb hl))

theorem massOnly (x l r : ℝ) (h : x=l+r+r+l) : x=2*(l+r) := by linarith

theorem torsion (t d s : ℝ) (h₁ : t+s+d=0) (h₂ : t+s-d=0) :
    d=0 ∧ t= -s := by constructor <;> linarith

theorem fixedScale (t d : ℝ) (h₁ : t+d=0) (h₂ : t-d=0) :
    t=0 ∧ d=0 := by constructor <;> linarith

theorem weakMix (x y a b : ℝ) (h : b*x=y*a) (k : b*y=x*a) :
    (x^2-y^2)*a=0 := by linear_combination y*h-x*k

theorem noMix (x y a : ℝ) (h : (x^2-y^2)*a=0) (k : x^2 ≠ y^2) :
    a=0 := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr k)

theorem echo (x y c t : ℝ) (hk : x*y=1) (h : c^2+t^2=1) :
    c^2+(x^2+y^2)*t^2/2=1+(x-y)^2*t^2/2 := by
  linear_combination h+t^2*hk

theorem fixedEcho (x t : ℝ) (h : x=2) (ht : t^2=1/2) :
    (1+(x-1/2)^2*t^2/2)/4=25/64 := by rw [h,ht]; norm_num

theorem excess (x t : ℝ) (hx : x ≠ 0) (ht : t ≠ 0) :
    1 < 1+x^2*t^2/2 := by
  have h := mul_pos (sq_pos_of_ne_zero hx) (sq_pos_of_ne_zero ht)
  linarith

theorem spacing (a b c x y : ℝ) (h : a=b*x-c*y) (k : x^2-y^2=1) :
    a*(b*x+c*y)=b^2+(b^2-c^2)*y^2 := by
  rw [h]
  linear_combination b^2*k

theorem inverse (a b d t x y : ℝ) (hc : a+d=2*b*x)
    (hs : a*d=b^2-t*y^2) (hk : x^2-y^2=1) :
    t*((a+d)^2-4*b^2)=4*b^2*(b^2-a*d) := by
  rw [hc,hs]
  linear_combination 4*b^2*t*hk

theorem sign (a b c x : ℝ) (h : a+c=2*b*x)
    (ha : 0 < a+c) (hx : 0 < x) : 0 < b := by
  by_contra! hb
  nlinarith [mul_nonpos_of_nonpos_of_nonneg hb hx.le]

theorem rank (h w : ℝ) (eq : w=h) :
    (h+2*w)*(h-w)^2=0 := by rw [eq]; ring

theorem tangent (a b q : ℝ) (ha : a= -1) (hb : b= -1) :
    a+b-2*q=2*(-q-1) := by linarith

theorem stretch (h l : ℝ) (hh : 0 < h) (hl : 0 < l) :
    0 < (h*l)^2 := sq_pos_of_ne_zero (mul_pos hh hl).ne'

theorem nodistance (a b t : ℝ) (hab : a*b=1) : (a*t)*b=t := by
  linear_combination t*hab

theorem action (r h : ℝ) : 4*h^2*r+24*h^4=4*h^2*(r+6*h^2) := by ring

theorem torsionCost (k s p : ℝ) (hp : 0 < p) :
    k^2/(2*p)+s*k=(k+p*s)^2/(2*p)-p*s^2/2 := by
  field_simp
  ring

theorem ratio (x a b : ℝ) (ha : a=x+b) (hb : b=1/4) (hx : x=9/64) :
    a=25/64 := by linarith

theorem margin (d : ℝ) (h : |d| ≤ 15/1000) :
    55/1000 < (25/64-1/4)/2-d := by linarith [(abs_le.mp h).2]

theorem ttl (x y z a b c : ℝ) (ha : a=0) (hb : b=0) (hc : c=0)
    (ht : x+y+c=0) : (x,y,z,a,b,c)=(x,-x,z,0,0,0) := by
  have hy : y= -x := by linarith
  rw [ha,hb,hc,hy]

end L454
#print axioms L454.curvature
#print axioms L454.split
#print axioms L454.reciprocal
#print axioms L454.invisible
#print axioms L454.spectrum
#print axioms L454.adjoint
#print axioms L454.massOnly
#print axioms L454.torsion
#print axioms L454.fixedScale
#print axioms L454.weakMix
#print axioms L454.noMix
#print axioms L454.echo
#print axioms L454.fixedEcho
#print axioms L454.excess
#print axioms L454.spacing
#print axioms L454.inverse
#print axioms L454.sign
#print axioms L454.rank
#print axioms L454.tangent
#print axioms L454.stretch
#print axioms L454.nodistance
#print axioms L454.action
#print axioms L454.torsionCost
#print axioms L454.ratio
#print axioms L454.margin
#print axioms L454.ttl
