import Mathlib
namespace L470

theorem complement (x y z p u v : ℂ) :
    -p*(x*(u-1)+y*(v-1))+p*(y*z*(v-1)+x*z*(u-1)) =
      p*(1-z)*(x*(1-u)+y*(1-v)) := by ring

theorem normalize (x y z : ℂ) (h : 1-x ≠ 0) (k : 1-y ≠ 0) (l : 1-z ≠ 0) :
    (1-z)*x / ((1-x)*(1-y)*(1-z)) = (x/(1-x))*(1+y/(1-y)) := by
  field_simp <;> ring

theorem parity (a b c d : ℝ) :
    1+a*(1-(-1))+b*(1-(-1))+c*(1-1)+d*(1-1)=1+2*(a+b) := by ring

theorem invert1 (a b u : ℝ) (h : u=1+2*(a+b)) : a+b=(u-1)/2 := by linarith

theorem invert2 (s t k : ℝ) (h : k=1+s+2*t) : t=(k-1-s)/2 := by linarith

theorem recover (a b u v : ℝ) (h : a+b=u) (k : a-b=v) :
    a=(u+v)/2 ∧ b=(u-v)/2 := by constructor <;> linarith

theorem odds (a b r : ℝ) (h : a=b*r) : a+b+(a-b)=r*(a+b-(a-b)) := by linarith

theorem ident (b r s : ℝ) (h : b ≠ 0) (g : b*r=b*s) : r=s :=
  mul_left_cancel₀ h g

theorem twice (p m r t : ℝ) (h : p=m*r^2) (k : p+m=t) :
    (p-m)*(r^2+1)=t*(r^2-1) := by rw [← k, h]; ring

theorem predict (a b c d : ℝ) :
    (a-b+2*(c-d))^2 + a+b+4*(c+d) - (a-b+2*(c-d))^2 = (a+b)+4*(c+d) := by ring

theorem noise (a b r : ℝ) (h : a=b*r) :
    (a+b)*(r-1)=(a-b)*(r+1) := by rw [h]; ring

theorem pooling (x y : ℝ) (h : x>0) (g : y>0) :
    (x+y)^2>x^2+y^2 := by nlinarith [mul_pos h g]

theorem first (p m : ℝ) (h : 2*p=1+m) : 2*(1-p)=1-m := by linarith

theorem heat (E q w t : ℝ) (h : E=w*q+t) : E-w*q=t := by linarith

theorem reverse (a b x y : ℝ) : a*(x-y)+b*(y-x)=(a-b)*(x-y) := by ring

theorem passive (p x y : ℝ) (a : p≥0) (b : x≥0) (c : y≥0) : p*x*y≥0 :=
  mul_nonneg (mul_nonneg a b) c

theorem stopping (a b c : ℝ) (h : a+b+c=1) : 1-2*b-c=a-b := by linarith

theorem reward (d m r v s : ℝ) (h : d*r=m) (g : d*s=v) :
    d*(s+r^2)=v+r*m := by rw [← g, ← h]; ring

theorem drift (x y d : ℝ) (h : d>0) (k : x>y) : d*x>d*y := mul_lt_mul_of_pos_left k h

theorem scale (a b t : ℝ) : (a*t)*b=(b*t)*a := by ring

end L470
#print axioms L470.complement
#print axioms L470.normalize
#print axioms L470.parity
#print axioms L470.invert1
#print axioms L470.invert2
#print axioms L470.recover
#print axioms L470.odds
#print axioms L470.ident
#print axioms L470.twice
#print axioms L470.predict
#print axioms L470.noise
#print axioms L470.pooling
#print axioms L470.first
#print axioms L470.heat
#print axioms L470.reverse
#print axioms L470.passive
#print axioms L470.stopping
#print axioms L470.reward
#print axioms L470.drift
#print axioms L470.scale

namespace L470
theorem unalias (x y a b u v : ℝ) (h : u=x+a*y) (g : v=y+b*x) :
    u-a*v=(1-a*b)*x := by rw [h,g]; ring

theorem alias_unique (x y X Y a b : ℝ) (h : x+a*y=X+a*Y)
    (g : y+b*x=Y+b*X) (k : 1-a*b ≠ 0) : x=X := by
  have p : (1-a*b)*x=(1-a*b)*X := by linear_combination h-a*g
  exact mul_left_cancel₀ k p

theorem fold (m k : ℕ) (h : k ≤ m) (r : ℝ) :
    r^(m-k)*r^k=r^m := by rw [← pow_add,Nat.sub_add_cancel h]

theorem ambiguity (x y a : ℝ) (h : x+y=a) (d : ℝ) : x+d+(y-d)=a := by linarith
end L470
#print axioms L470.unalias
#print axioms L470.alias_unique
#print axioms L470.fold
#print axioms L470.ambiguity
