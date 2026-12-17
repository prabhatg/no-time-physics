import Std
namespace Twist

theorem detOne (n : Int) : n+n+n+(-3)*n=0 := by omega
theorem corner (x t : Nat) (_hx : x<4) (_ht : t<3) :
   ((3*x-3*t=0 ∧ 3*t-3*x=0) ↔ x=t) := by omega
theorem obstruction (extra : Int) (h : 3-27+extra=0) :
    extra=24 := by omega
theorem transfer (a b c : Int) :
    ((a-b)%3+(b-c)%3)%3=(a-c)%3 := by omega
theorem closed (a b c : Int) :
    ((a-b)+(b-c)+(c-a))%3=0 := by omega
theorem compare : 100*(29*32 - 29*29) > (32*32:Nat) := by decide
#print axioms detOne
#print axioms corner
#print axioms obstruction
#print axioms transfer
#print axioms closed
#print axioms compare
end Twist
