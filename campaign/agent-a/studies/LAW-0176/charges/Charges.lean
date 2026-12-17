import Std
namespace Charges
set_option maxHeartbeats 4000000
macro "norm176" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals omega))

def cube (a : Int) := a*a*a
def twice (a : Int) := a+a
def thrice (a : Int) := a+a+a
def six (a : Int) := twice (thrice a)

theorem eliminate (q u d l e n : Int) (c : 2*q+u+d=0) (w : 3*q+l=0)
    (g : 6*q+3*u+3*d+2*l+e+n=0) :
    u= -q-(d+q) ∧ d= -q+(d+q) ∧ l= -(thrice q) ∧
    e=thrice q + (e-3*q) ∧ n=thrice q-(e-3*q) := by
  unfold thrice
  omega

theorem cubic (q x y : Int) :
  six (cube q) + thrice (cube (-q-x)) + thrice (cube (-q+x))
    + twice (cube (-(thrice q))) + cube (thrice q+y) + cube (thrice q-y) =
  six (thrice (q*((y-x)*(y+x)))) := by
  simp only [six,twice,thrice,cube]
  norm176

theorem branches (q x y : Int) (h : six (thrice (q*((y-x)*(y+x))))=0) :
    q=0 ∨ x=y ∨ x= -y := by
  simp only [six,twice,thrice] at h
  have k : q*((y-x)*(y+x)) = 0 := by omega
  rcases Int.mul_eq_zero.mp k with a|a
  · exact Or.inl a
  rcases Int.mul_eq_zero.mp a with b|b <;> omega

theorem dirac (q u d l e n : Int)
    (w : 3*q+l=0) (a : q+u+3=0) (b : q+d-3=0) (c : l+e-3=0) (f : l+n+3=0) :
    u= -q-3 ∧ d= -q+3 ∧ l= -3*q ∧ e=3*q+3 ∧ n=3*q-3 := by omega

theorem neutral (q n : Int) (a : n=3*q-3) (b : n+n=0) : q=1 := by omega

theorem shiftedSum (a b c : Int) (s : a+b+c=0) :
    cube a + cube b + cube c = thrice (a*b*c) := by
  have k : c= -a-b := by omega
  rw [k]
  simp only [cube,thrice]
  norm176

theorem zeroOne (a b c : Int) (h : thrice (a*b*c)=0) :
    a=0 ∨ b=0 ∨ c=0 := by
  unfold thrice at h
  have k : a*b*c=0 := by omega
  rcases Int.mul_eq_zero.mp k with f|f
  · rcases Int.mul_eq_zero.mp f with e|e <;> omega
  · omega

theorem evenSquare (x k : Int) (h : x=k+k) :
    x*x=twice (twice (k*k)) := by
  rw [h]
  simp only [twice]
  norm176

theorem sameN (g j x y : Int) (a : 3≤g) (b : g≤8) (c : 3≤j) (d : j≤8)
    (e : 120*g+216*x=120*j+216*y ∨ 120*g+288*x=120*j+288*y) : g=j := by
  omega

theorem mixedResidue (g j x y : Int) (a : 3≤g) (b : g≤8) (c : 3≤j) (d : j≤8)
    (e : 120*g+216*x=120*j+288*y) (h : g≠j) :
    (j=g+3 ∧ 3*x-4*y=5) ∨ (j=g-3 ∧ 3*x-4*y= -5) := by omega

theorem cap (g h : Int) (a : 3≤g) (b : g≤8) (w : 16*g+3*h=120) :
    g=3 ∨ g=6 := by omega

theorem lowFamily (x y k : Int) (h : 3*x-4*y=5)
    (a : x=4*k ∨ x=4*k+1) : False := by omega
theorem highFamily (x y k : Int) (h : 3*x-4*y= -5)
    (a : 2*y=3*k ∨ 2*y=3*k+2) : False := by omega

theorem flavor (q q' d h : Int) (a : q+d=h) (b : q'+d=h) : q=q' := by omega
theorem anomalyRatio (g r : Int) (c : 33-4*g>0) (w : 15*g-44>0)
    (n : r=43-8*g) : 3≤g ∧ g≤8 ∧ (r>0 ↔ g≤5) := by omega
#print axioms eliminate
#print axioms cubic
#print axioms branches
#print axioms dirac
#print axioms neutral
#print axioms shiftedSum
#print axioms zeroOne
#print axioms evenSquare
#print axioms sameN
#print axioms mixedResidue
#print axioms cap
#print axioms lowFamily
#print axioms highFamily
#print axioms flavor
#print axioms anomalyRatio
end Charges
