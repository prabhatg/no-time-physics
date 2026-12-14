import Std
namespace Event
theorem cycle (a b r s : Int) (f : r=b-a) (g : s=a-b) : r+s=0 := by omega
theorem sameState (a r : Int) (h : r>0) : r ≠ a-a := by omega
theorem phase (p q dx dy : Int) (x : dy=dx) (y : q= -p) :
    p*dx+q*dy = 0 := by rw [x,y,Int.neg_mul]; omega
theorem optical (a b m x : Int) (f : a= -595*x) (g : b=283*x-m) :
    a-b= -878*x+m := by omega
theorem link (a c y x : Int) (f : 100*y= -695*x)
    (g : 13400*a=9*x) (h : 100*c= -878*x+100*a) :
    93130*c=117643*y := by omega
theorem missing (n k p z : Nat) (s : n=k+p+z) : k+p≤n := by omega
theorem copy (n a b : Int) (f : a=n) (g : b=n) : (a-b)*(a-b)=0 := by rw [f,g]; simp
theorem noCancellation (n a b : Int) : (a+n)-(b+n)=a-b := by omega
theorem twoMeans (a b r s : Int) (f : a=r) (g : b=s) : a-b=r-s := by omega
#print axioms cycle
#print axioms sameState
#print axioms phase
#print axioms optical
#print axioms link
#print axioms missing
#print axioms copy
#print axioms noCancellation
#print axioms twoMeans
end Event
