import Std

namespace Audit

theorem twist (a b i r : Int) (n : 0 ≤ a+b) (ia : a ≤ i) (ib : b ≤ r-i)
    (il : 0 ≤ i) (ir : i ≤ r) : -r ≤ -a ∧ -a ≤ r := by
  omega

theorem oddPair (n m total : Nat) (d : n=m) (remainder : n+m ≤ total)
    (h : total=1) : n=0 ∧ m=0 := by omega

theorem neutral (m n : Nat) (charge : -3+3*(m:Int)+0*(n:Int) = 0) : m=1 := by omega

-- Common ambient correction cancels from every physical difference.
theorem removeCommon (u v w x y : Int)
    (a : u=w-x) (b : v=w-y) : u-v=y-x := by omega

-- Test of flavor differences for two aligned columns, over integer representatives.
theorem aligned (a : Fin 3 → Int) (x y : Int) (i j : Fin 3) :
    (x*a i)*(y*a j)-(x*a j)*(y*a i) = 0 := by
  simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]

-- Vanishing cross minors with a nonzero B column imply all A minors vanish.
theorem forceRankOne (a b i u v w : Int) (nz : w ≠ 0)
    (h : a*w=u*i) (k : b*w=v*i) : a*v=b*u := by
  have hh : (a*v-b*u)*w=0 := by
    rw [Int.sub_mul, Int.mul_right_comm a v w, Int.mul_right_comm b u w, h, k]
    simp [Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  have h0 := (Int.mul_eq_zero.mp hh).resolve_right nz
  omega

#print axioms twist
#print axioms oddPair
#print axioms neutral
#print axioms removeCommon
#print axioms aligned
#print axioms forceRankOne
end Audit
