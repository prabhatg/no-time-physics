import Std
namespace Bills
theorem free (n : Int) :
    2*n-2*n = 0 ∧ 2*(2*n)-3*(2*n)+2*n=0 := by omega

theorem price (d s h : Int) (p : h=32+4*d+s) :
    450-h+32+4*d+s=6*75 := by omega

theorem count (n m : Int) (h : n=8) (i : m=16) :
    32+4*n+m=80 ∧ 32+4*n+m≤84 := by omega
#print axioms free
#print axioms price
#print axioms count
end Bills
