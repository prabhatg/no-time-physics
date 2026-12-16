import Std
namespace Edge

-- A common additive spectator shifts both energies on the same scale.
theorem cancel (u v c : Int) : (u+c)-(v+c)=u-v := by omega

-- For each finite momentum split, use the same tangent v and intercept c.
-- The premise on photons adds over any number of emissions, including negative k.
theorem threshold (a b r p q k P v c T : Int)
    (la : a ≥ c+v*p) (lb : b ≥ c+v*q) (lr : r ≥ v*k)
    (momentum : p+q+k=P) (sat : T=c+c+v*P) :
    a+b+r ≥ T := by
  rw [sat, ← momentum, Int.mul_add, Int.mul_add]
  omega

theorem block (r w b d : Int) :
    d*(d*r*r+(r*w*b+r*w*b)) + w*w*b*b =
      (d*r+w*b)*(d*r+w*b) := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_comm, Int.mul_assoc,
    Int.mul_left_comm]
  omega

-- Numerator after adding the two transverse resolvents.
theorem crossed (s l e : Int) :
   (2-s)*(l-e)-s*(l+e)=(1-s)*l+(1-s)*l-(e+e) := by
  simp only [Int.mul_sub,Int.mul_add,Int.sub_mul,Int.one_mul]
  omega

-- Coefficients are cleared integers in units shared by both readings.
theorem kinetic (p q z c : Int) (hp : p ≠ 0) (fit : (c+z)*p*p = 0) :
    (c+z)*q*q = 0 := by
  have h := Or.resolve_right (Int.mul_eq_zero.mp fit) hp
  have h' := Or.resolve_right (Int.mul_eq_zero.mp h) hp
  rw [h', Int.zero_mul,Int.zero_mul]

-- After the angular integration by parts, integrate x² with mean p²/3.
theorem average (X P : Int) (h : X+X+X=P) :
    6*(5*X-P) = 4*P := by omega

#print axioms cancel
#print axioms threshold
#print axioms block
#print axioms crossed
#print axioms kinetic
#print axioms average
end Edge
