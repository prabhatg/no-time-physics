import Std
namespace Maxwell

-- Factoring midpoint phases out leaves real link differences x,y,z.
-- Apply each component identity in cyclic order.
theorem curlCurl (x y z a b c : Int) :
  y*(y*a-x*b)-z*(x*c-z*a) =
    (x*x+y*y+z*z)*a-x*(x*a+y*b+z*c) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.sub_mul,Int.mul_assoc,
    Int.mul_comm,Int.mul_left_comm]
  omega

theorem noLongitudinal (x y z a b c : Int) :
  x*(y*c-z*b)+y*(z*a-x*c)+z*(x*b-y*a)=0 := by
  simp only [Int.mul_sub,Int.mul_assoc,Int.mul_comm,Int.mul_left_comm]
  omega

theorem transverse (x y z a b c : Int) (div : x*a+y*b+z*c=0) :
    y*(y*a-x*b)-z*(x*c-z*a)=(x*x+y*y+z*z)*a := by
  rw [curlCurl,div,Int.mul_zero,Int.sub_zero]

-- Edge value without denominators. A is the inverse hyperbolic
-- cosine in the target model. Use its value at 7 as a symbol.
theorem edge {R : Type} [Mul R] [OfNat R 4] [OfNat R 7]
    (assoc : ∀ x y z : R,x*y*z=x*(y*z))
    (comm : ∀ x y : R,x*y=y*x)
    (A : R → R) (a omega D Z : R)
    (edgeEnergy : a*omega=A 7)
    (edgeDifference : a*a*D=4)
    (matched : Z*D=omega*omega) :
    Z*4=A 7*A 7 := by
  rw [←edgeDifference, ←edgeEnergy]
  calc
    Z*(a*a*D) = a*a*(Z*D) := by
      rw [← assoc, comm Z (a*a), assoc]
    _ = (a*omega)*(a*omega) := by
      rw [matched, assoc a omega (a*omega), assoc a a (omega*omega),
          ←assoc omega a omega, comm omega a, assoc a omega omega]

#print axioms curlCurl
#print axioms transverse
#print axioms noLongitudinal
#print axioms edge
end Maxwell
