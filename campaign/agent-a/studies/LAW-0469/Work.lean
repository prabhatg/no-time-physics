import Mathlib
namespace L469

theorem minimum_factor (x : ℝ) :
    (3+x^2)^2-16*x=(x-1)^2*(x^2+2*x+9) := by ring

theorem optimal (x : ℝ) : 16*x ≤ (3+x^2)^2 := by
  have hp : 0 ≤ (x-1)^2*(x^2+2*x+9) :=
    mul_nonneg (sq_nonneg _) (by nlinarith [sq_nonneg (x+1)])
  linarith [minimum_factor x]

theorem unique_min (x : ℝ) (h : (3+x^2)^2=16*x) : x=1 := by
  have hp : 0 < x^2+2*x+9 := by nlinarith [sq_nonneg (x+1)]
  have g : (x-1)^2*(x^2+2*x+9)=0 := by rw [← minimum_factor, h]; ring
  have k := (mul_eq_zero.mp g).resolve_right hp.ne'
  nlinarith

theorem frequency (l a T : ℝ) (h : 3*a*T^2=l) :
    3*(l+a*T^2)=4*l := by linarith

theorem scale (l a T b : ℝ) (h : 3*a*T^2=l) :
    (l+a*(T*b)^2)^2=(l+a*T^2)^2*(3+b^2)^2/16 := by
  rw [← h]; ring

theorem variance (x s : ℝ) : (1+s-2*x)-(1-x)=s-x := by ring

theorem current (a b g r : ℝ) : -(2*g*a-r*b)+(2*g*a-r*b)=0 := by ring

theorem balance (a b g r : ℝ) (h : 2*g*a=r*b) :
    a*(2*g+r)=r*(a+b) := by linarith

theorem memory (p q f r : ℝ) :
    (f*(1-p)+(1-r)*p)-(f*(1-q)+(1-r)*q)=(1-f-r)*(p-q) := by ring

theorem preserve (f r p q : ℝ) (h : f+r<1) (k : p>q) :
    (1-f-r)*(p-q)>0 :=
  mul_pos (by linarith) (by linarith)

theorem coexist (f r : ℝ) (h : f+r=1) (k : r<1/10) : f>9/10 := by linarith

theorem escape_bound (f r : ℝ) (h : f≤9/10) (k : r≤1/1000) :
    99/1000≤1-f-r := by linarith

theorem exchange (A B d : ℝ) (g : A>B) (k : d>0) : (B-A)*d<0 :=
  mul_neg_of_neg_of_pos (by linarith) k

theorem curvature (x y a d : ℝ) :
    (x+a*d+y*d^2/2)+(x-a*d+y*d^2/2)-2*x=y*d^2 := by ring

theorem charge (a b d : ℝ) : (a-d)+(b+d)=a+b := by ring

theorem ledger (x y d : ℝ) : (x-2*d)-2*(y-d)=x-2*y := by ring

theorem drift (a b k : ℝ) (h : a>b) (g : k>0) : k*a>k*b :=
  mul_lt_mul_of_pos_left h g

theorem noise (a b d : ℝ) : (a-b)^2+4*a*b=(a+b)^2 := by ring

theorem energy (f t s : ℝ) : f+t*s-t*s=f := by ring

theorem barrier (c a b : ℝ) : (c-b)-(c-a)=a-b := by ring

end L469
#print axioms L469.minimum_factor
#print axioms L469.optimal
#print axioms L469.unique_min
#print axioms L469.frequency
#print axioms L469.scale
#print axioms L469.variance
#print axioms L469.current
#print axioms L469.balance
#print axioms L469.memory
#print axioms L469.preserve
#print axioms L469.coexist
#print axioms L469.escape_bound
#print axioms L469.exchange
#print axioms L469.curvature
#print axioms L469.charge
#print axioms L469.ledger
#print axioms L469.drift
#print axioms L469.noise
#print axioms L469.energy
#print axioms L469.barrier
