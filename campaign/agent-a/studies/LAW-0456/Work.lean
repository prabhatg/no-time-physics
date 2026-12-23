import Mathlib

namespace L456

theorem threshold (b x : ℝ) (hb : b > 0) :
    1 ≤ 1+b*(1-x)^2 := by nlinarith [mul_nonneg hb.le (sq_nonneg (1-x))]

theorem aligned (b x : ℝ) (hb : b > 0) (h : 1+b*(1-x)^2=1) : x=1 := by
  have t := (mul_eq_zero.mp (show b*(1-x)^2=0 by linarith)).resolve_left hb.ne'
  nlinarith

theorem coexist (b x : ℝ) :
    x*(1+b*(1-x)*(1-3*x))-x*(1+b*(1-x)^2)=2*b*x^2*(x-1) := by ring

theorem traceLock (b s : ℝ) (h : (4*b+4)*s=4*b) (ht : 3*s=1) :
    2*b=1 := by
  linear_combination (b+1)*ht-3/4*h

theorem ratio (b w : ℝ) (h : 2*b=1) (hw : w=1+b) : 2*w=3 := by linarith

theorem bulk (b u t : ℝ) (h : 2*b=1) (ha : 4*b*u=2*t) :
    u=t := by linear_combination (1/2)*ha-u*h

theorem wall (x y b : ℝ) :
    x^2 + (b*y*(1-y^2))^2=(x+b*y*(1-y^2))^2-2*x*b*y*(1-y^2) := by ring

theorem virial (g v q : ℝ) (h : g+3*(v-q)=0) :
    g+v+q-2*q=2*g/3 := by linarith

theorem gauged (x y a : ℝ) : (x+a)+(y-a)=x+y := by ring

theorem flux (a b t : ℝ) :
    a^2/2 + b^2/2 + a*(t-b)=(a-b)^2/2+a*t := by ring

theorem defect (p q s : ℝ) (h : q=1-p*s) : 2*(1-q)=2*p*s := by linarith

theorem tension (T v a : ℝ) (ht : T=v^2) (ha : v=6*a) :
    T=36*a^2 := by rw [ht,ha]; ring

theorem common (a b t : ℝ) : t+3*(a-b)+3*(a+b)=t+6*a := by ring

theorem color (a b : ℝ) (h : a+b=0) : b= -a := by linarith

theorem qed (u d e : ℝ) (h : u+d=0) (he : 4*u+d+3*e=0) :
    e= -u := by linarith

theorem gravityAnomaly (u d e n : ℝ) (h : u+d=0) (he : e= -u)
    (hg : 3*u+3*d+e+n=0) : n=u := by linarith

theorem colorOperator (q u d h a b : ℝ) (hu : -q+u-h+a=0) (hd : -q+d+h+b=0) :
    2*q-u-d=a+b := by linarith

theorem determinant (s t n m : ℤ) (h : s=t) (k : s=n*m) : t=n*m := by rw [← h,k]

theorem opposite (u d s p n : ℝ) (hp : 2*p=u-d-s) (hn : 2*n=d-u-s) :
    p-n=u-d ∧ p+n= -s := by constructor <;> linarith

theorem signs (u d s p n : ℝ) (hp : 2*p=u-d-s) (hn : 2*n=d-u-s)
    (ha : |s|<u-d) : p>0 ∧ n<0 := by
  rcases abs_lt.mp ha with ⟨hl,hr⟩
  constructor <;> linarith

theorem magnetic (a b f g k : ℝ) (h : a=k*b) :
    (f+a)-k*(g+b)=f-k*g := by rw [h]; ring

theorem rank (a b c d x y : ℝ) (h : a*d-b*c≠0)
    (p : a*x+b*y=0) (q : c*x+d*y=0) : x=0 ∧ y=0 := by
  constructor
  · exact (mul_eq_zero.mp (show (a*d-b*c)*x=0 by linear_combination d*p-b*q)).resolve_left h
  · exact (mul_eq_zero.mp (show (a*d-b*c)*y=0 by linear_combination a*q-c*p)).resolve_left h

theorem margin (b s : ℝ) (hb : b ≤ 35/1000) (hs : s ≤ 9/100) :
    58/100-2*b > (258/100+269/100)*s := by linarith

theorem gaugeClock (a b t : ℝ) : (a+t)-(b+t)=a-b := by ring

theorem trial (g h : ℝ) (hp : g>0) (hh : h>0) : (g*h)^2>0 :=
  sq_pos_of_ne_zero (mul_pos hp hh).ne'

theorem telescoping (n : ℕ) (f : ℕ → ℝ) (h : f n = f 0) :
    ∑ i ∈ Finset.range n, (f (i+1)^2-f i^2)=0 := by
  have step : ∀ j : ℕ, ∑ i ∈ Finset.range j, (f (i+1)^2-f i^2)=f j^2-f 0^2 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => rw [Finset.sum_range_succ, ih]; ring
  rw [step n,h,sub_self]

theorem conservedWeight (n q a b w : ℝ) (hq : n*q=w*a^2)
    (ha : a≠0) : n*q*(b/a)=w*a*b := by
  rw [hq]
  field_simp
  ring

theorem boundary (n m f g : ℝ) :
    (n+m)/2*(g^2-f^2)+(m-n)/2*(g^2+f^2)=m*g^2-n*f^2 := by ring

end L456
#print axioms L456.threshold
#print axioms L456.aligned
#print axioms L456.coexist
#print axioms L456.traceLock
#print axioms L456.ratio
#print axioms L456.bulk
#print axioms L456.wall
#print axioms L456.virial
#print axioms L456.gauged
#print axioms L456.flux
#print axioms L456.defect
#print axioms L456.tension
#print axioms L456.common
#print axioms L456.color
#print axioms L456.qed
#print axioms L456.gravityAnomaly
#print axioms L456.colorOperator
#print axioms L456.determinant
#print axioms L456.opposite
#print axioms L456.signs
#print axioms L456.magnetic
#print axioms L456.rank
#print axioms L456.margin
#print axioms L456.gaugeClock
#print axioms L456.trial
#print axioms L456.telescoping
#print axioms L456.conservedWeight
#print axioms L456.boundary
