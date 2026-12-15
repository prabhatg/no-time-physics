import Std
namespace CompactReview

-- Integer identities extend to angles in arbitrary common units.
theorem gauge (x y z w : Int) :
    (y-x)+(z-y)-(z-w)-(w-x) = 0 := by omega

-- x/s and y/s denote the real and imaginary parts of a plaquette.
theorem winding (x y s : Int) (circle : x*x+y*y=s*s) :
    2*(s*(s-x))-y*y=(s-x)*(s-x) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm x s]
  omega

-- Unnormalized Fourier symbol for a stencil of center weight s-2d+r,
-- each axial pair weight d-r, and corner sum r. Here u,v are cosines
-- scaled by an arbitrary common t.
theorem symbol (s d r u v t : Int) :
    (s-d-d+r)*t*t+(d-r)*(u+v)*t+r*u*v =
    s*t*t-d*(t-u)*t-d*(t-v)*t+r*(t-u)*(t-v) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul, Int.mul_assoc,
    Int.mul_comm, Int.mul_left_comm]
  omega

-- Equal responses on one axis do not depend on r.
theorem axial (s d r u t : Int) :
    (s-d-d+r)*t*t+(d-r)*(u+t)*t+r*u*t =
    s*t*t-d*(t-u)*t := by
  rw [symbol]
  simp

-- A squared reading leaves a two-way sign ambiguity.
theorem absEq (x y : Int) (h : x*x=y*y) : x=y ∨ x= -y := by
  have m : (x-y)*(x+y)=0 := by
    simp only [Int.sub_mul,Int.mul_add,Int.mul_comm x y]
    omega
  have q := Int.mul_eq_zero.mp m
  omega

-- The two axial readings suffice even for signed weights.
theorem twoAxes (s d b : Int) (pos : s>0)
    (half : (s-d)*(s-d)=(s-b)*(s-b))
    (edge : (s-d-d)*(s-d-d)=(s-b-b)*(s-b-b)) : d=b := by
  have h := absEq _ _ half
  have e := absEq _ _ edge
  omega

-- Once d is known, at most one r matches all three mixed readings.
theorem mixed (s d r h : Int) (pos : s>0)
    (aa : (s-2*d+r)*(s-2*d+r)=(s-2*d+h)*(s-2*d+h))
    (bb : (s-4*d+4*r)*(s-4*d+4*r)=(s-4*d+4*h)*(s-4*d+4*h))
    (ab : (s-3*d+2*r)*(s-3*d+2*r)=(s-3*d+2*h)*(s-3*d+2*h)) : r=h := by
  have a := absEq _ _ aa
  have b := absEq _ _ bb
  have c := absEq _ _ ab
  omega


-- Direct inversion uses only normalized squared readings. Common
-- denominator s for both signed coefficients.
theorem linearD (s d : Int) :
    (s-d-d)*(s-d-d)-4*((s-d)*(s-d))+3*(s*s)=4*(s*d) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm d s]
  omega

theorem linearR (s d r : Int) :
    16*((s-d-d+r)*(s-d-d+r))+
    (s-d-d-d-d+r+r+r+r)*(s-d-d-d-d+r+r+r+r)-
    8*((s-d-d-d+r+r)*(s-d-d-d+r+r))+5*(s*s)+
    2*((s-d-d)*(s-d-d))-16*((s-d)*(s-d))=8*(s*r) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.add_mul,Int.mul_add,
    Int.mul_comm d s,Int.mul_comm r s,Int.mul_comm r d]
  omega

#print axioms linearD
#print axioms linearR
#print axioms gauge
#print axioms winding
#print axioms symbol
#print axioms axial
#print axioms absEq
#print axioms twoAxes
#print axioms mixed
end CompactReview
