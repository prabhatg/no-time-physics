import Std
namespace Metric
set_option maxHeartbeats 5500000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Equal circular halves, after angular integration
theorem variance (a b A B : Int) (h : A=2*a) (k : B=2*b+4*a*a) :
    2*B-3*A*A=4*(b-a*a) := by rw [h,k]; poly

-- Two distinct sharp radii
theorem distinct (a b : Int) :
    a*a+b*b+4*a*b=(a+b)*(a+b)+2*a*b := by poly

theorem gridMargin : 32 * (510*480+1600000) < 8 * 16000 * 480 := by decide
theorem Aminimum : 92*4 = 8*45+8 := by decide
theorem momentBound : 2*101*100*8464 < 3*99*99*6075 := by decide
theorem phi : 8 * 5025335516471 > 38355131695104 ∧ 8 * 2 < 23 := by decide

theorem logseries2 (a b : Int) : b-2*a*a=b-4*a*a+2*a*a := by poly
theorem logseries3 (a b c : Int) :
    c-9*a*b+12*a*a*a=c-9*a*(b-2*a*a)-6*a*a*a := by poly

-- A uniform change of lapse in a Coulomb state
theorem virial (a b t v : Int) (h : v= -2*t) :
    (a-1)*t+(b-1)*v=(a-2*b+1)*t := by rw [h]; poly

theorem transition (a b t v : Int) (h : v= -t) :
    (a-1)*t+(b-1)*v=(a-b)*t := by rw [h]; poly

theorem calibrated (a b u : Int) (h : a-2*b= -u) (k : a=b) :
    a=u ∧ b=u := by omega

theorem contact (d a b : Int) : d+3*(b-a)-1=(d-1)+3*(b-a) := by omega

theorem vacuum (w c p : Int) : (w+c)-((p+w)+c)= -p := by omega
theorem improvement (p q s : Int) : p*(q*s)-p*q*s=0 := by poly

-- Invert the triangular radial moment equations through eighth order
theorem fourth (a b A B : Int) (h : A=2*a) (k : B=2*b+4*a*a) :
    B-A*A=2*b := by rw [h,k]; poly
theorem sixth (a b c A U C : Int)
    (h : A=2*a) (k : U=2*b) (s : C=2*c+18*a*b) :
    2*C-9*A*U=4*c := by rw [h,k,s]; poly
theorem eighth (a b c d A U V D : Int)
    (h : A=2*a) (k : U=2*b) (s : V=4*c) (w : D=2*d+32*a*c+36*b*b) :
    D-4*A*V-9*U*U=2*d := by rw [h,k,s,w]; poly

-- A higher radial moment is forced negative even if variance is nonnegative
theorem obstruction (a b c d A U V D : Int)
    (h : A=2*a) (k : U=2*b) (s : V=4*c) (w : D=2*d+32*a*c+36*b*b)
    (m : D-4*A*V-9*U*U<0) (pos : 0≤d) : False := by
  have e := eighth a b c d A U V D h k s w
  omega

-- Uniform law, common denominator 60 for the moments and their derivatives.
theorem accidental (j : Int) (h : 30-5*j=0) :
  3*(20*60-2*30*30)-5*j*60+4*30*5*j=0 ∧
  (5 : Int)*(5*((15 : Int)*60*60-9*30*20*60+12*30*30*30)-27*60*60+
      9*(30*20+30*30)*60-36*30*30*30)=2*30*30*30 := by omega
end Metric
