import Std
namespace Change

-- An orthogonal lift L preserves response if it acts on the inverse kernel
-- and the source at the same time. Embed rectangular blocks in a larger ring.
class Product (M : Type) extends Mul M, OfNat M 1 where
  assoc : ∀ a b c : M, a*b*c=a*(b*c)
  left : ∀ a : M, 1*a=a
open Product
variable {M : Type} [Product M]
theorem response (L R X v w : M) (h : R*L=1) :
    (w*R)*(L*X*R)*(L*v)=w*X*v := by
  simp only [assoc]
  rw [← assoc R L v, h, left, ← assoc R L (X*v),h,left]

-- With R*L=1, a different source cannot give a new pole by
-- conjugation of the entire rank-one problem.
theorem transport (L R X Y : M) (h : R*L=1) :
    (L*X*R)*(L*Y*R)=L*(X*Y)*R := by
  simp only [assoc]
  rw [← assoc R L (Y*R),h,left]

-- Same-dimensional diagonal shell with energies b_i and b_j.
theorem rotate (i j a b k : Int) (h : k*(j-i)=b-a) :
    a + (k*j-i*k) = b := by
  rw [Int.mul_sub,Int.mul_comm k i] at h
  omega
theorem obstruction (x y u v : Int)
    (h : x-y=u) (j : x-y=v) (k : u ≠ v) : False := by omega
-- A common trace defect plus a single source defect times two
-- different couplings cannot vanish at both settings unless both vanish.
theorem twoCosts (d f g h : Int) (a : d=g*f) (b : d=h*f)
    (c : g≠h) : d=0 ∧ f=0 := by
  have q : (g-h)*f=0 := by rw [Int.sub_mul]; omega
  have p := Int.mul_eq_zero.mp q
  rcases p with u|u
  · omega
  · simp [u] at a
    exact ⟨a,u⟩
#print axioms response
#print axioms transport
#print axioms rotate
#print axioms twoCosts
end Change
