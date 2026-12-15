import Std
namespace Pole

-- Cleared energy ticks. A positive source perturbation cP raises the floor
-- at least to r, while a trial places the ground energy at most u.
theorem residue (e r u cost : Int) (ground : e ≤ u) (shift : r ≤ e + cost) :
    r-u ≤ cost := by omega

-- Two independent states below the shifted floor would admit a nonzero
-- combination killed by the rank-one readout, contradicting that floor.
theorem cancel {F V : Type} [Mul F] [Sub F] [Zero F] [Sub V]
    (mul : F → V → V) (f : V → F)
    (hom : ∀ a v, f (mul a v) = a*f v)
    (sub : ∀ a b, f (a-b) = f a-f b)
    (comm : ∀ x y : F, x*y=y*x) (diff : ∀ x : F, x-x=0)
    (v w : V) : f (mul (f w) v - mul (f v) w) = 0 := by
  rw [sub,hom,hom,comm,diff]

-- If every photon pays at least b plus a subadditive cost, any
-- occupation pays b per photon plus the cost of the net momentum.
theorem budget {G : Type} [Add G] [Zero G]
    (c o : G → Nat) (b : Nat) (cz : c 0=0)
    (tri : ∀ i j, c (i+j) ≤ c i + c j)
    (each : ∀ i, c i + b ≤ o i) (s : List G) :
    c (s.foldr (·+·) 0) + s.length*b ≤ (s.map o).sum := by
  induction s with
  | nil => simp [cz]
  | cons i s ih =>
    have t := tri i (s.foldr (·+·) 0)
    have h := each i
    simp only [List.foldr_cons,List.length_cons,List.map_cons,List.sum_cons,Nat.add_mul,Nat.one_mul]
    omega

theorem signedGram (x y : Int) :
    (x-y)*(x-y) + (x+y)*(x+y) = 2*(x*x+y*y) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add]
  omega

#print axioms residue
#print axioms cancel
#print axioms budget
#print axioms signedGram
end Pole
