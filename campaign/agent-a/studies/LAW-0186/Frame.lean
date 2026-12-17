import Std
namespace Frame
set_option maxHeartbeats 7000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Integral of product of interpolated flat-link responses. 6 integral = 2ab+2cd+ad+bc.
theorem swapped (a b : Int) :
    2*a*b + 2*b*a + a*a+b*b - 6*a*b = (a-b)*(a-b) := by poly

theorem currents : 2*1*3+2*3*1+1*1+3*3=22 ∧ 6*1*3=18 := by decide

-- cos >= 24/25 on arc 1/12 of the circle. Sg bounded by 48 beta per vertex.
theorem margin (r β : Int) (hr : 8192 ≤ r) (hb : β ≤ 8) :
    r*11*24 > r*9*25 + (48*β+3)*27*25 := by omega

-- Gram test against a physical off-diagonal minor.
theorem minor (a b d : Int) (ha : 0 ≤ a) (hd : 0 ≤ d) (hab : a < b) (hdb : d < b) :
    a*d < b*b := by
  have h := Int.mul_le_mul_of_nonneg_right (Int.le_of_lt hab) hd
  have k := Int.mul_lt_mul_of_pos_left hdb (Int.lt_of_le_of_lt ha hab)
  omega

theorem gramTwo (a b c d : Int) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)*(a*c+b*d)=(a*d-b*c)*(a*d-b*c) := by poly

def dot (a b : List Int) : Int := match a,b with
  | x::xs,y::ys => x*y+dot xs ys
  | _,_ => 0
theorem dotPos (a : List Int) : 0 ≤ dot a a := by
  induction a with
  | nil => simp [dot]
  | cons x xs ih =>
    simp only [dot]
    have h : 0 ≤ x*x := by
      by_cases hx : 0 ≤ x
      · exact Int.mul_nonneg hx hx
      · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    omega

-- Corner Gaussian completion and coordinate inclusion probabilities.
theorem center (x y r n : Int) :
    n*(x-2*r*y+n*r*r)=n*x-y*y+(n*r-y)*(n*r-y) := by poly
theorem inclusion (x : Int) : 4+2*(4-x)=2*(6-x) := by omega
theorem step (x y z : Int) : x*(y+z)=x*y+x*z := by poly
theorem constantMode : (1+2)^4 = 81 := by decide
theorem weight (x y z w : Int) :
    (6-x)*(6-y)*(6-z)*(6-w)=(6-y)*(6-w)*(6-x)*(6-z) := by poly

-- A temporal line shifts a raw gap-squared diagnostic, but not energy differences.
theorem offset (e m a : Int) :
    (e+a)*(e+a)-(m+a)*(m+a) = e*e-m*m+2*a*(e-m) := by poly
theorem cancel (x y a : Int) : x+a-(y+a)=x-y := by omega
theorem eliminate (p q u v t x y k : Int) (a : u+t*p=k*x) (b : v+t*q=k*y) :
    t*(y*p-x*q)=x*v-y*u := by
  have h : y*(u+t*p)=x*(v+t*q) := by rw [a,b];poly
  calc
    _ = y*(u+t*p)-x*(v+t*q)+x*v-y*u := by poly
    _ = _ := by rw [h];omega

-- Strictly future displacement: speed ratio bounded by fastest segment.
theorem relay (r s a b t u : Int) (ha : r*a ≤ s*t) (hb : r*b ≤ s*u) :
    r*(a+b) ≤ s*(t+u) := by rw [Int.mul_add,Int.mul_add];omega

theorem twoCurrent (a b c d : Int) :
    (a+c)*b-(b+d)*a+((a+c)*d-(b+d)*c)=0 := by poly
theorem ward (u v w a b : Int) : (a+v-u)+(b+w-v)=a+b+w-u := by omega

-- Auxiliary T=K^2 removes negative signs but loses the choice of square root.
theorem alias (k : Int) : (-k)*(-k)=k*k := by poly
end Frame
