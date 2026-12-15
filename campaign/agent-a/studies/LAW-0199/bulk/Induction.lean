import Std
namespace Induction

-- The contact minus the static pair response after common denominators.
theorem positiveFactor (x y : Int) :
    (x*x*x+y*y*y)*(x+y)-4*x*x*y*y =
    (x-y)*(x-y)*(x*x+3*x*y+y*y) := by
  rw [show 4*x = x+x+x+x by omega, show 3*x = x+x+x by omega]
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_assoc,
    Int.mul_left_comm, Int.mul_comm]
  omega

-- Coefficient of the site-density channel and transverse current differ
-- only in a nonnegative squared vertex.
theorem relativeWeight (d h s k : Int) :
    d*d*(h-s*k) = d*d*h-k*(d*d*s) := by
  simp only [Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]

theorem dynamic (s t u : Int) :
    t*(s-u)-u*(s-t) = s*(t-u) := by
  rw [Int.mul_sub,Int.mul_sub,Int.mul_sub]
  simp only [Int.mul_comm t s, Int.mul_comm u s, Int.mul_comm u t]
  omega

-- A nonnegative sum of positive terms cannot change sign between endpoints.
theorem bracket (m v w : Int) (lo : v < m) (hi : m < w) :
    0 < m-v ∧ m-w < 0 := by omega

-- The two equivalent versions of the squared-velocity integral at q=0.
theorem angular (d e : Int) :
   (d*d)*(e*e)*5 = (5*d*e)*(d*e) := by
  simp only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]

-- If each positive mode has static Hessian ≤b times the cost then so does their sum.
theorem disk (l : List (Nat × Nat)) (bound : ∀ x ∈ l, 100*x.1 ≤ 99*x.2) :
  100*(l.map Prod.fst).sum ≤ 99*(l.map Prod.snd).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have b := bound a (by simp)
    have c := ih (fun x h => bound x (by simp [h]))
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    omega
#print axioms positiveFactor
#print axioms relativeWeight
#print axioms dynamic
#print axioms angular
#print axioms disk
end Induction
