import Std
namespace Ward
theorem cut (s t u : Int) (h : s=2*t+u) : s-u=2*t := by omega
theorem source (b B c C : Int) (h : 2*b+c = B) (g : 2*C+c = B) : b=C := by omega
theorem blocking (a : Int) (h : a = -a) : a=0 := by omega
theorem oddPhoton (a : Int) : -(-a)=a := by omega
theorem trace (w v a b k : Int) (h : w ≠ v) (g : a ≠ b)
    (p : a*(w-v)=k) (r : b*(w-v)=k) : False := by
  have z : (a-b)*(w-v)=0 := by rw [Int.sub_mul,p,r]; omega
  rcases Int.mul_eq_zero.mp z with e | e <;> omega
#print axioms cut
#print axioms source
#print axioms blocking
#print axioms oddPhoton
#print axioms trace
end Ward
