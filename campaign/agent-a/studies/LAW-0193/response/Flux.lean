import Std
namespace Flux
-- Endomorphisms after extending the slice basis to the full sample.
variable {M : Type} [Mul M]
theorem double (S B G L : M)
    (assoc : ∀ x y z : M, x*y*z=x*(y*z))
    (li : ∀ x : M, x*B*S=x) :
    (B*G*B)*(S*L*S)=B*(G*L)*S := by
  rw [← assoc, ← assoc,li, ← assoc B G L]
theorem flux (S B X Y : M) (assoc : ∀ x y z : M, x*y*z=x*(y*z))
    (ri : ∀ x : M, x*S*B=x)
    (li : ∀ x : M, x*B*S=x) :
    (X*B)*(S*S)*(B*Y)=X*Y := by
  rw [←assoc _ S S,li,←assoc,ri]
theorem transported (S B G X : M) (assoc : ∀ x y z : M, x*y*z=x*(y*z))
    (ri : ∀ x : M, x*S*B=x)
    (li : ∀ x : M, x*B*S=x) :
    (B*G*B)*(S*S)*(B*X)=B*(G*X) := by
  rw [←assoc _ S S,li,←assoc,ri,assoc]
theorem car [Sub M] [Add M] (I D A G H L J : M)
    (assoc : ∀ x y z : M, x*y*z=x*(y*z))
    (id1 : ∀ x : M, I*x=x) (id2 : ∀ x : M, x*I=x)
    (ad1 : ∀ x y z : M, x*(y+z)=x*y+x*z)
    (ad2 : ∀ x y z : M, (x+y)*z=x*z+y*z)
    (sub1 : ∀ x y z : M, x*(y-z)=x*y-x*z)
    (sub2 : ∀ x y z : M, (x-y)*z=x*z-y*z)
    (cancel : ∀ x y z w : M, (x+y)+(x+z)-((x+y)+(z+w))=x-w)
    (dg : D*G=I) (ha : H*A=I) (d : D=I+L) (a : A=I+J) :
    D*(G+H-I)*A=I-L*J := by
  rw [sub1,ad1,dg,id2,sub2,ad2,id1,assoc D H A,ha,id2]
  rw [a,d,ad2,id1,ad1,id2,cancel]
-- Compression of positive CAR to two disjoint antichains.
-- Use a singular pair of unit vectors and subtract the floor.
theorem overlap (unit t delta : Int)
   (floor : 2*delta ≤ unit+unit-t-t) : t ≤ unit-delta := by omega
theorem deficit (d s b : Nat)
    (strict : s < b) (cost : s*s+d=b*b) : 0 < d := by
  have h := Nat.mul_lt_mul_of_lt_of_lt strict strict
  omega
#print axioms flux
#print axioms transported
#print axioms car
end Flux
theorem noRawSplit (particle hole total : Int)
   (missing : particle = 0 ∧ hole = 0) (car : particle+hole=total)
   (strict : 0<total) : False := by omega
#print axioms noRawSplit
