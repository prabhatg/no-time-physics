-- Coefficients in Z[t]/(t^3 - 2). The nonintegral amplitudes X,T are
-- represented by 2X and 2T. This checks the reduced equations after
-- clearing denominators, plus the four remaining rows of Jd.
namespace Rescue
abbrev Trip := Int × Int × Int
def mul (x y : Trip) : Trip :=
  (x.1*y.1 + 2*(x.2.1*y.2.2 + x.2.2*y.2.1),
   x.1*y.2.1 + x.2.1*y.1 + 2*x.2.2*y.2.2,
   x.1*y.2.2 + x.2.1*y.2.1 + x.2.2*y.1)
def twiceX : Trip := (0,3,0)
def twiceT : Trip := (0,0,-3)
theorem witness : mul twiceX twiceT = (-18,0,0) ∧
    mul twiceT twiceT = (0,18,0) ∧
    mul twiceT (mul twiceT twiceT) = (-108,0,0) := by decide
-- Coordinates (1,7,17,22), with row 17 doubled.
def image (d3 d5 d19 : Int) : Int × Int × Int × Int :=
  (2*d19, -d3+d5, 5*(d3-d5), -d3-d5)
theorem finalLift : image 18 10 14 = (28,-8,40,-28) := by decide
theorem equivariantFailure (x y z : Int) :
    image x y z ≠ (28,-8,76,-28) := by
  simp [image]
  omega
theorem leftRight (l q r : Int) : 3*(l+q) = 3*(l+r) ↔ q = r := by omega
#print axioms witness
#print axioms finalLift
#print axioms equivariantFailure
#print axioms leftRight
end Rescue
