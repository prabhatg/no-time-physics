import Std
namespace Toron

-- Momentum labels in units of half a spatial lattice mode.
theorem commonTwist (n m a : Int) : (n+a)-(m+a)=n-m := by omega
theorem relativeTwist (n m a : Int) : (n+a)-(m-a)=n-m+2*a := by omega
theorem lift (n m a w : Int) :
  (n-w)+(a+w)=n+a ∧ (m-w)+(a+w)=m+a := by omega
theorem split (n : Int) : (0+n) - (-2*n+n) = 2*n := by omega

-- At a single pole cosh(E)+2 times B is constant. A denominator-cleared
-- cross multiplication between the moving and rest equations follows.
theorem cross (x y b c k : Int) (h : x*b=k) (g : y*c=k) :
    x*b = y*c := h.trans g.symm

-- A common phase sweep preserves only equal winding modulo its order.
theorem alias (u v k n : Int) (p : 0 < n) (eq : u-v=k*n)
    (h : -n < u-v ∧ u-v < n) : u=v := by
  by_cases hp : 0 < k
  · have t := Int.mul_le_mul_of_nonneg_right (show 1 ≤ k by omega) (show 0 ≤ n by omega)
    simp at t
    omega
  by_cases hm : k < 0
  · have t := Int.mul_le_mul_of_nonneg_right (show k ≤ -1 by omega) (show 0 ≤ n by omega)
    simp at t
    omega
  have : k=0 := by omega
  simp [this] at eq
  omega

#print axioms alias
#print axioms relativeTwist
end Toron
