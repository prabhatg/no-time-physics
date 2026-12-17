import Std
namespace Closure

-- A common positive inner product is inconsistent with a nonzero shear.
theorem shear {M V : Type} [Add V] [Add M] [Zero M]
    (dot : V → V → M) (A : V → V)
    (left : ∀ x y z, dot (x+y) z = dot x z + dot y z)
    (cancel : ∀ a b : M, a+b=a → b=0)
    (e v : V) (plus : A e = e+v) (fix : A v=v)
    (isom : dot (A e) (A v) = dot e v) : dot v v=0 := by
  rw [plus,fix,left] at isom
  exact cancel _ _ isom

-- A product of nonnegative row costs with nonnegative gains.
theorem dual {I : Type} (x w : I → Int)
    (nn : ∀ i, 0 ≤ x i) (pos : ∀ i, 0 ≤ w i)
    (s : List I) : 0 ≤ (s.map (fun i => x i * w i)).sum := by
  induction s with
  | nil => simp
  | cons i s ih =>
    simp only [List.map_cons,List.sum_cons]
    exact Int.add_nonneg (Int.mul_nonneg (nn i) (pos i)) ih

-- Every through path can either visit the next event or skip it.
def reserve : Nat → Nat
  | 0 => 0
  | n+1 => 3^n + 2 * reserve n

theorem horizon (n : Nat) : reserve n + 2^n = 3^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [reserve,Nat.pow_succ,Nat.pow_succ]
    omega

theorem incoming (n : Nat) : 1 ≤ 2^n := Nat.one_le_two_pow

-- Reversible kick control in the frequency representation.
theorem kms (u v q : Int) (h : u=q*v) :
    (u+v)*(q-1) = (u-v)*(q+1) := by
  rw [h]
  simp only [Int.mul_sub,Int.mul_add,Int.add_mul,Int.sub_mul,Int.mul_one]
  rw [Int.mul_comm v q]
  omega

#print axioms shear
#print axioms dual
#print axioms horizon
#print axioms kms
end Closure

namespace Closure
theorem signed (through rejected incoming : Int)
    (h : through + rejected = incoming) :
    through + rejected + rejected - rejected = incoming := by omega

theorem antiparticleOnly (gain loss norm : Int)
    (defect : gain < norm) (pos : 0 ≤ loss) : gain-loss ≠ norm := by omega

theorem wickIm (n x y : Int) :
    ((n+1)*x+n*x)*y = (2*n+1)*(x*y) := by
  simp only [Int.add_mul,Int.one_mul,Int.mul_assoc]
  omega

theorem wickReverse (x y : Int) : x*(-y)+x*y=0 := by
  rw [Int.mul_neg]; omega

#print axioms signed
#print axioms antiparticleOnly
#print axioms wickIm
#print axioms wickReverse
end Closure
