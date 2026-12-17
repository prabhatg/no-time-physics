import Std
namespace Tape

theorem GaussWalk (x a y q : Int) :
  (x-q) + (a+q-q) + (y+q) = x+a+y := by omega

theorem arrival (s d l total : Int) (h : s+l=total) :
  (s+d)+(s-d)+(s-d)+(s+d)+4*l=4*total := by omega

theorem refinement (p a one : Int) (h : 5*a=one) (g : p=4*a) :
  5*p=4*one := by omega

theorem fulltag (u : Bool) : (!(!u)) = u := by cases u <;> rfl

theorem energy (k q b : Int) :
  (k+q)*(k+q)+(b-(k*q+q*k+q*q)) = k*k+b := by
  simp only [Int.add_mul, Int.mul_add]
  omega

theorem budget (k : Int) : 4 ≤ 8*k+4 ∨ 8*k+4 ≤ -4 := by omega

theorem retained (k : Int) : 16*k+16=0 ↔ k= -1 := by omega

theorem independentSurvival (n : Nat) (x : Nat) (h : 4*x ≤ n) : 0 ≤ n - 4*x ∧ n - 4*x + 4*x = n := by omega
#print axioms energy
#print axioms arrival
end Tape
