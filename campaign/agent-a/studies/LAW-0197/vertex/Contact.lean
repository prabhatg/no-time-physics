import Std

namespace Contact

-- Both time orderings of the inverse response, including the mixed contact.
-- R can be a matrix algebra. k generates the infinitesimal gauge change.
theorem twoInsertions {R : Type} [Mul R] [Add R] [Sub R] [OfNat R 1]
    (assoc : ∀ x y z : R, x*y*z=x*(y*z))
    (dl : ∀ x y z : R, x*(y-z)=x*y-x*z)
    (dr : ∀ x y z : R, (x-y)*z=x*z-y*z)
    (l : ∀ x : R, 1*x=x) (r : ∀ x : R, x*1=x)
    (cancel : ∀ a b c d : R, (a-b)+(c-d)-(a-d)=c-b)
    (G H k J : R) (inv : H*G=1) (rinv : G*H=1) :
    (G*J)*(G*(H*k-k*H)*G) + (G*(H*k-k*H)*G)*(J*G)
      - G*(J*k-k*J)*G = k*(G*J*G)-(G*J*G)*k := by
  have strip : G*(H*k-k*H)*G = k*G-G*k := by
    rw [dl, dr, ←assoc G H, rinv, l, ←assoc G k, assoc (G*k), inv, r]
  rw [strip, dl, dr, dl G (J*k), dr]
  simp only [assoc]
  exact cancel _ _ _ _

-- Same stress divergence on each sheet, including transverse improvements.
theorem stress (s t h k a b : Int) (ward : a=k-h) (tr : b=0) :
    (s+t)*(a+b)-(t-s)*(k+h)=2*(s*k-t*h) := by
  rw [ward, tr, Int.add_zero, Int.add_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.mul_add, Int.mul_add]
  omega

-- Local sine translation with field-dependent covariant shift D.
-- Splits off the source torque F[H,D], even with arbitrary coefficients H,D.
theorem balance {R : Type} [Mul R] [Add R] [Sub R]
    (a : ∀ x y z : R, x*y*z=x*(y*z))
    (dl : ∀ x y z : R, x*(y-z)=x*y-x*z)
    (dr : ∀ x y z : R, (x-y)*z=x*z-y*z)
    (cancel : ∀ a b c d : R, (a-b)-(c-d)+(b-d)=a-c)
    (H F D : R) :
    (H*F-F*H)*D - (D*F-F*D)*H + F*(H*D-D*H) = H*F*D-D*F*H := by
  simp only [dr,dl,a]
  exact cancel _ _ _ _

-- Each pure gauge insertion on a path equals its endpoint difference.
theorem gauge (p : List Int) (a b : Int) :
    (p.foldl (fun z x => (z.1+(x-z.2),x)) (0,a) |> fun z => z.1+(b-z.2)) = b-a := by
  have aux : ∀ (l : List Int) (x y : Int), let z := l.foldl (fun z t => (z.1+(t-z.2),t)) (x,y)
                                         z.1+(b-z.2) = x+(b-y) := by
    intro l
    induction l with
    | nil => intros; rfl
    | cons i rest ih =>
      intro x y
      simp only [List.foldl_cons]
      have h := ih (x+(i-y)) i
      simp only at h
      omega
  exact (aux p 0 a).trans (Int.zero_add _)

-- Mixed derivative of an exponential of a nonlinear angle. Coefficients
-- of 1 and i in z_XY are -X*Y and Z at a phase with cosine c and sine s.
theorem parity (c s X Y Z : Int) :
    c*(-(-X)*(-Y)) - (-s)*(-Z) = c*(-X*Y)-s*Z := by
  simp only [Int.neg_mul,Int.mul_neg,Int.neg_neg]

-- Paired orientations +4 and -4. Norm of a translated mode.
theorem norm (x y a b : Int) :
    (x+y)*(x+y)+(x-y)*(x-y)+2*(a*a+b*b)
      = 2*(x*x+y*y+a*a+b*b) := by
  simp only [Int.add_mul,Int.sub_mul,Int.mul_add,Int.mul_sub]
  omega

-- A symmetric local finite impulse response normalized to one has no
-- nonzero outer tap. At twice its maximal lag r only opposite endpoints meet.
theorem outerTap (x y : Int) (sym : x=y) (vanish : x*y=0) : x=0 := by
  rw [←sym] at vanish
  exact (Int.mul_eq_zero.mp vanish).elim id id

-- Even part of a fourth source coefficient eliminates its unknown linear term.
theorem fourth (baseline odd loss : Int) (positive : 0 < loss) :
    (baseline+odd-loss)+(baseline-odd-loss)<2*baseline := by omega

#print axioms twoInsertions
#print axioms stress
#print axioms balance
#print axioms gauge
#print axioms parity
#print axioms norm
#print axioms outerTap
#print axioms fourth
end Contact

namespace Crossing
-- Cleared face products. The 1+1 kernel has numerator
-- x²+u²+2(xu)², with x=cos(p/2), u=cosh(e/2).
theorem mixed (x y u v : Int) :
    (x-y)*(u+v)+(u-v)*(x+y)=2*(x*u-y*v) := by
  simp only [Int.sub_mul, Int.mul_add, Int.mul_comm u x, Int.mul_comm u y,
    Int.mul_comm v x, Int.mul_comm v y]
  omega
theorem normDiff (x y : Int) : (x-y)*(x+y)=x*x-y*y := by
  simp only [Int.sub_mul, Int.mul_add, Int.mul_comm y x]
  omega
theorem ward (x y u v : Int) :
    (x-y)*((x+y)+(x*u+y*v)*(u+v)) +
    (u-v)*((u+v)+(x*u+y*v)*(x+y)) =
    (x*x+u*u+2*(x*u*(x*u)))-(y*y+v*v+2*(y*v*(y*v))) := by
  rw [Int.mul_add (x-y), Int.mul_add (u-v), normDiff, normDiff]
  rw [Int.mul_left_comm (x-y) (x*u+y*v), Int.mul_left_comm (u-v) (x*u+y*v)]
  have H : (x*u+y*v)*((x-y)*(u+v))+(x*u+y*v)*((u-v)*(x+y))
        = 2*((x*u)*(x*u)-(y*v)*(y*v)) := by
    rw [←Int.mul_add, mixed, Int.mul_left_comm (x*u+y*v) 2,
        Int.mul_comm (x*u+y*v) (x*u-y*v), normDiff]
  omega

-- The continuum normalization ratio is AM/GM.
theorem amgm (a b : Int) (neq : a ≠ b) : 4*(a*b) < (a+b)*(a+b) := by
  have H : 0 < (a-b)*(a-b) := by
    by_cases g : a < b
    · have h := Int.mul_pos (Int.sub_pos_of_lt g) (Int.sub_pos_of_lt g)
      rw [←Int.neg_sub b a,Int.neg_mul,Int.mul_neg,Int.neg_neg]
      exact h
    · exact Int.mul_pos (show 0 < a-b by omega) (show 0 < a-b by omega)
  simp only [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_comm b a] at *
  omega
#print axioms mixed
#print axioms normDiff
#print axioms ward
#print axioms amgm
end Crossing
