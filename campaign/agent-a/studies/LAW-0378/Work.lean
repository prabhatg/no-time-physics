import Mathlib
noncomputable section
namespace L378
open Finset

def u (x y : ℝ) := x-y
def v (x y z : ℝ) := x+y-2*z
def defect (x y z : ℝ) := (u x y)^4-(u x y)^2*(v x y z)^2
def axial (x y z : ℝ) := (v x y z)^4-9*(u x y)^4
def orient (x y z : ℝ) := (x-y)*(y-z)*(z-x)/2

theorem rotate (x y z : ℝ) :
    u y z=(v x y z-u x y)/2 ∧ v y z x= -(3*u x y+v x y z)/2 := by
  unfold u v
  constructor <;> ring
theorem cyclic (x y z : ℝ) :
    defect x y z + defect y z x + defect z x y = 0 := by
  unfold defect u v
  ring
theorem fourth (x y z : ℝ) :
    axial x y z + axial y z x + axial z x y = 0 := by
  unfold axial u v
  ring
theorem second (x y z : ℝ) :
    (v x y z)^2+(v y z x)^2+(v z x y)^2 =
    3*((u x y)^2+(u y z)^2+(u z x)^2) := by
  unfold u v
  ring
theorem cov (x y z : ℝ) :
    u x y*v x y z+u y z*v y z x+u z x*v z x y=0 := by
  unfold u v
  ring
theorem orientation (x y z : ℝ) :
    orient x y z=orient y z x ∧ orient x y z= -orient y x z := by
  unfold orient
  constructor <;> ring
theorem offset (x y z a b : ℝ) :
    defect (a*x+b) (a*y+b) (a*z+b)=a^4*defect x y z := by
  unfold defect u v
  ring

theorem avgZero (s : Finset ℕ) (w x y z : ℕ → ℝ) (d : ℝ)
    (h : ∑ i ∈ s,w i*defect (x i) (y i) (z i)=d)
    (j : ∑ i ∈ s,w i*defect (y i) (z i) (x i)=d)
    (k : ∑ i ∈ s,w i*defect (z i) (x i) (y i)=d) : d=0 := by
  have a : (∑ i ∈ s,w i*defect (x i) (y i) (z i))+
      (∑ i ∈ s,w i*defect (y i) (z i) (x i))+
      (∑ i ∈ s,w i*defect (z i) (x i) (y i))=0 := by
    rw [←sum_add_distrib,←sum_add_distrib]
    apply sum_eq_zero
    intro i _
    rw [←mul_add,←mul_add,cyclic,mul_zero]
  rw [h,j,k] at a
  linarith

theorem innovation (x y z : ℝ) :
    3*x-3*(x+y)/2=3*u x y/2 ∧ 3*(x+y)/2-(x+y+z)=v x y z/2 := by
  unfold u v
  constructor <;> ring
theorem scaled (x y z : ℝ) :
    (3*u x y/2)^4-9*(3*u x y/2)^2*(v x y z/2)^2 =
    81/16*defect x y z := by unfold defect; ring
theorem mixed (p q r : ℝ) (h : p=9*q) :
    p-3*r=9*(q-r/3) := by linarith
theorem excess (rate a b : ℝ) (hr : 0<rate)
    (ha : a=3*(3/2:ℝ)^2+3/(2*rate)) (hb : b=(3/2:ℝ)*(1/2:ℝ)) :
    9*b<a := by
  have k : 0 < 3/(2*rate) := by positivity
  linarith
theorem polarize (a b c d : ℝ) :
    ((a+b)^4-(a+b)^2*(c+d)^2)+((a-b)^4-(a-b)^2*(c-d)^2)
    -2*(a^4-a^2*c^2)-2*(b^4-b^2*d^2)=
    2*(6*a^2*b^2-a^2*d^2-b^2*c^2-4*a*b*c*d) := by ring

theorem pairCov (f g h : ℝ) :
    2*h-2*f*g=2*(h-f*g) := by ring
theorem normCov (f g h n j : ℝ) (hf : f≠0) (hg : g≠0)
    (hn : 2*n*j^2=1) :
    j^2*n*(2*(h-f*g))/(f*g)=h/(f*g)-1 := by
  field_simp
  linear_combination (h-f*g)*hn
theorem inverse (f g : ℝ) (hf : f≠0) (hg : g≠0) :
    f/(f*g)-1=1/g-1 := by field_simp; ring
theorem rareCost (n a j : ℝ) (hn : 0<n) (h : 2*n*j^2=a^2)
    (k : j^2≤1) : a^2≤2*n := by
  nlinarith [mul_le_mul_of_nonneg_left k hn.le]
theorem ratio (m c p : ℝ) (hp : 0<p) (h : m≤c*p) :
    m/p≤c := (div_le_iff₀ hp).mpr h
theorem select (s f n b : ℝ) (h : s+f=0) (k : s=n*b) :
    n*b= -f := by linarith
theorem collision (a b c : ℝ) :
    (a+b+c)^2-(a^2+b^2+c^2)=2*(a*b+a*c+b*c) := by ring
theorem exchange (v m a x : ℝ) (ha : a≠0) :
    v+x+(m-a*x)/a=v+m/a := by field_simp; ring
theorem terminal (v m a b c x y z t : ℝ) (h : x+y+z=0) :
    v+x+y+z+(m-a*x-b*y-c*z)/t-(v+m/t)= -(a*x+b*y+c*z)/t := by
  rw [show v+x+y+z=v by linarith]
  ring
theorem eventPair (a b x : ℝ) : (a+x)+(b-x)=a+b := by ring
theorem half (a b c d : ℝ) :
    (a+b)+(a+c)+(a+d)=(a+b+c+d)+2*a := by ring
theorem parity (a b c : ℝ) :
    (a+b)+(a+c)+(b+c)=2*(a+b+c) := by ring
theorem conjugate (s a b c : ℝ) :
    (s+2*a*b*c)+(s-2*a*b*c)=2*s := by ring
theorem commonGain (p q r g : ℝ) (hg : g≠0) (hr : r≠0) :
    (g*p-g*q)/(g*r)=(p-q)/r := by field_simp; ring
theorem dilation (f x y : ℝ) :
    (f*x)^2-(f*y)^2=f^2*(x^2-y^2) := by ring
theorem countScale (n a b : ℝ) (hb : b≠0) :
    n/b^4*(a*b)^4=n*a^4 := by field_simp; ring
end L378
#print axioms L378.rotate
#print axioms L378.cyclic
#print axioms L378.fourth
#print axioms L378.second
#print axioms L378.cov
#print axioms L378.orientation
#print axioms L378.offset
#print axioms L378.avgZero
#print axioms L378.innovation
#print axioms L378.scaled
#print axioms L378.mixed
#print axioms L378.excess
#print axioms L378.polarize
#print axioms L378.pairCov
#print axioms L378.normCov
#print axioms L378.inverse
#print axioms L378.rareCost
#print axioms L378.ratio
#print axioms L378.select
#print axioms L378.collision
#print axioms L378.exchange
#print axioms L378.terminal
#print axioms L378.eventPair
#print axioms L378.half
#print axioms L378.parity
#print axioms L378.conjugate
#print axioms L378.commonGain
#print axioms L378.dilation
#print axioms L378.countScale

namespace L378
theorem lens (s : ℝ) : (1-s/2)^3*(1+s/2)=1-s+s^3/4-s^4/16 := by ring
theorem slope (s : ℝ) : -1+3*s^2/4-s^3/4= -(s-2)^2*(s+1)/4 := by ring
def warp (t d r : ℝ) := 1+6*t*r*(1-r)+d*r*(3*r-2)
theorem endLength (t d : ℝ) : warp t d 1=1+d := by unfold warp; ring
theorem simpson (t d : ℝ) :
    (warp t d 0+4*warp t d (1/2)+warp t d 1)/6=1+t := by unfold warp; ring
end L378
#print axioms L378.lens
#print axioms L378.slope
#print axioms L378.endLength
#print axioms L378.simpson

namespace L378
-- Current integrated on directed edges. Reachability from a reference vertex
-- is supplied. Summation uses no time stamps.
variable {I : Type} (E : I → I → Prop) (w : I → I → ℝ) (r : I)
inductive PathSum : I → ℝ → Prop where
  | start : PathSum r 0
  | step {i j : I} {s : ℝ} : PathSum i s → E i j → PathSum j (s+w i j)

theorem integral (f : I → ℝ) (grad : ∀ i j, E i j → w i j=f j-f i)
    (i : I) (s : ℝ) (path : PathSum E w r i s) : s=f i-f r := by
  induction path with
  | start => ring
  | step _ h ih => rw [ih,grad _ _ h]; ring

theorem pathIff (reach : ∀ i, ∃ s, PathSum E w r i s) :
    (∀ i s t, PathSum E w r i s → PathSum E w r i t → s=t) ↔
    (∃ f : I → ℝ, ∀ i j, E i j → w i j=f j-f i) := by
  constructor
  · intro same
    choose f hf using reach
    refine ⟨f, ?_⟩
    intro i j h
    have a := same j _ _ (PathSum.step (hf i) h) (hf j)
    linarith
  · rintro ⟨f,h⟩ i s t u v
    exact (integral E w r f h i s u).trans (integral E w r f h i t v).symm

theorem freeConstant (f : I → ℝ) (a : ℝ) (i j : I) :
    (f j+a)-(f i+a)=f j-f i := by ring
theorem bianchi (dR dT g J : ℝ) (traceFreeDiv : dR/2-dR/4=g*(J-dT/4)) :
    (dR+g*dT)/4=g*J := by linarith
theorem totalStress (dL J g : ℝ) (h : dL=g*J) : g*J-dL=0 := by linarith
theorem sign (q g j l : ℝ) (hg : 0<g) (hq : 0≤q) (a : j= -q)
    (b : l=g*j) : l≤0 := by
  rw [b,a]
  exact mul_nonpos_of_nonneg_of_nonpos hg.le (neg_nonpos.mpr hq)
theorem sourceSign (s : Finset ℕ) (q dt : ℕ → ℝ) (h : ∀ i ∈ s,0≤q i)
    (k : ∀ i ∈ s,0≤dt i) : (∑ i ∈ s,-q i*dt i)≤0 := by
  exact Finset.sum_nonpos (fun i hi => mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (h i hi)) (k i hi))
theorem kick (p k m : ℝ) :
    ((p+k)^2/(2*m)+(p-k)^2/(2*m))/2-p^2/(2*m)=k^2/(2*m) := by ring
theorem commutes {R : Type} [Ring R] (a b : R) (h : a*b=b*a) : a*(a*b-b*a)-(a*b-b*a)*a=0 := by rw [h,sub_self,mul_zero,zero_mul,sub_self]
theorem pinMoment (n m a f : ℝ) :
    n*a^2*f*(1-f)+m^2*f^2=n*a^2*f+f^2*(m^2-n*a^2) := by ring
theorem mixedPower (p a b x y : ℝ) : p*(a*x+b*y)=a*(p*x)+b*(p*y) := by ring
end L378
#print axioms L378.integral
#print axioms L378.pathIff
#print axioms L378.freeConstant
#print axioms L378.bianchi
#print axioms L378.totalStress
#print axioms L378.sign
#print axioms L378.sourceSign
#print axioms L378.kick
#print axioms L378.commutes
#print axioms L378.pinMoment
#print axioms L378.mixedPower

namespace L378
theorem stationaryCurrent (j₁ j₂ a b v w : ℝ)
    (horizontal : a=b) (later : v=w)
    (left : v-a=j₁) (right : w-b=j₂) : j₁=j₂ := by linarith
theorem compensator (j₁ j₂ a b v w : ℝ)
    (left : v-a=j₁) (right : w-b=j₂) :
    (w-v)-(b-a)=j₂-j₁ := by linarith
theorem heatMoment (m q r z : ℝ) (h : m+q=r*z)
    (hz : 0 < z) (hp : 0 < m) (hq : 0 ≤ q) : 0 < r := by
  exact pos_of_mul_pos_left (show 0 < r*z by linarith) hz.le
theorem burst (k p : ℝ) (hk : k≠0) (hp : p≠0) :
    p*(k/p)=k ∧ 2*(1/(2*k))*k^2=k := by
  constructor <;> field_simp <;> ring
theorem varODE (x y z a : ℝ) (h : 2*(y^2-x*z)=2*a*x^2)
    (hx : x≠0) : (x*z-y^2)/x^2= -a := by
  apply (div_eq_iff (pow_ne_zero 2 hx)).mpr
  linarith
end L378
#print axioms L378.stationaryCurrent
#print axioms L378.compensator
#print axioms L378.heatMoment
#print axioms L378.burst
#print axioms L378.varODE
