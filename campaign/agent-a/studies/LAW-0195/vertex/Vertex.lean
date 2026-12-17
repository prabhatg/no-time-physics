import Std

namespace Vertex

-- Moving through a list of fine links.
def grad (s : Int) : List Int → Int
| [] => 0
| y::ys => y - s + grad y ys

def endpt (s : Int) : List Int → Int
| [] => s
| y::ys => endpt y ys

theorem telescope (s : Int) (ys : List Int) : grad s ys = endpt s ys - s := by
  induction ys generalizing s with
  | nil => simp [grad,endpt]
  | cons y ys ih =>
    rw [grad, ih, endpt]
    omega

-- Differential form of gauge covariance. The unknown linear operator J
-- can be H itself or the first derivative applied to an arbitrary source.
theorem ward {R : Type} [Mul R] [Sub R]
    (assoc : ∀ x y z : R, (x*y)*z=x*(y*z))
    (disL : ∀ x y z : R, x*(y-z)=x*y-x*z)
    (disR : ∀ x y z : R, (x-y)*z=x*z-y*z)
    (g J x y C : R) (contact : C=J*g-g*J) :
    (x*C)*y = (x*J)*(g*y) - (x*g)*(J*y) := by
  rw [contact,disL,disR]
  simp only [assoc]

-- The trace response contains the seagull minus two dressed current insertions.
-- If one source is a gradient, its response cancels by cyclicity.
theorem seagull {R F : Type} [Mul R] [Sub R] [OfNat R 1] [Sub F]
    (assoc : ∀ x y z : R, (x*y)*z=x*(y*z))
    (disL : ∀ x y z : R, x*(y-z)=x*y-x*z)
    (disR : ∀ x y z : R, (x-y)*z=x*z-y*z)
    (one : ∀ x : R, 1*x=x)
    (tr : R → F) (cyc : ∀ x y, tr (x*y) = tr (y*x))
    (sub : ∀ x y, tr (x-y) = tr x - tr y)
    (H G g J : R) (inv : H*G=1) (rinv : G*H=1) :
    tr (G*(J*g-g*J)) = tr ((G*(H*g-g*H))*(G*J)) := by
  rw [disL,disL G (H*g),disR,sub,sub,←assoc G H,rinv,one,
      assoc G (g*H),assoc g H,←assoc H G,inv,one,
      ←assoc G J,cyc (G*J)]

-- The two frequency sheets share the same scalar recurrence at fixed momentum.
theorem sheets (u v c z : Int) (rel : u+v=2*c) (jump : u-v=z) :
    v+u=2*c ∧ v-u= -z := by omega

-- Its discrete stress carries the symmetrized contact difference.
theorem stress (a b h k : Int) :
    (a+b)*(k-h)-(b-a)*(k+h)=2*(a*k-b*h) := by
  rw [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_sub,Int.mul_add,Int.mul_add]
  omega

-- The chosen transverse coefficients agree axially and differ otherwise.
theorem split (a b c d : Int) (hb : b ≠ 0) (hc : c ≠ 0)
    (hd : d ≠ 0) : a+5*b*(c*d) ≠ a+7*b*(c*d) := by
  intro e
  rw [Int.mul_assoc,Int.mul_assoc 7] at e
  have h := Int.mul_ne_zero hb (Int.mul_ne_zero hc hd)
  omega

#print axioms telescope
#print axioms ward
#print axioms seagull
#print axioms sheets
#print axioms stress
#print axioms split
end Vertex

namespace Vertex
-- First-order pole matching after multiplication by the small denominator.
theorem pole (g x a r : Int) (match_eq : x=g*(a+x*r)) :
    x-g*(x*r)=g*a := by
  rw [Int.mul_add] at match_eq
  omega

-- Sign of a crossing amplitude reverses for the opposite charge, while
-- every paired contribution to the Hessian and seagull is unchanged.
theorem crossed (x y : Int) : (-x)*(-y)=x*y := by
  rw [Int.neg_mul,Int.mul_neg,Int.neg_neg]

#print axioms pole
#print axioms crossed
end Vertex
