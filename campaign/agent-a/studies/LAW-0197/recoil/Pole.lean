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

namespace Images
-- A uniform bound on a trial perturbation works on the moving and
-- rest blocks individually. Integers denote common directed ticks.
theorem bracket (bottom x y trial budget origin : Int)
    (low : bottom ≤ x) (pos : x ≤ y + origin)
    (test : y + origin ≤ trial + budget) :
    bottom - origin ≤ y ∧ y ≤ trial + budget - origin := by omega

theorem staticExclusion (gap target newGap newTarget d : Int)
    (miss : 101*target < 100*gap) (pos : 0 ≤ d)
    (bond : gap+d ≤ newGap)
    (lip : 100*newTarget ≤ 100*target+71*d) :
    101*newTarget < 100*newGap := by omega

theorem spectralWeight (cutMass energyMass slack : Int)
    (trial : energyMass ≤ cutMass - slack)
    (pos : 0 < slack) : energyMass < cutMass := by omega

#print axioms bracket
#print axioms staticExclusion
#print axioms spectralWeight
end Images

namespace Images
theorem sumBudget (f g : Nat → Int) (s : List Nat)
    (h : ∀ i, 25 * f i ≤ 16 * g i) :
    25 * (s.map f).sum ≤ 16 * (s.map g).sum := by
  induction s with
  | nil => simp
  | cons i s ih =>
    simp only [List.map_cons,List.sum_cons]
    have each := h i
    omega
#print axioms sumBudget
end Images

namespace Recoil
-- With the same particle emitted twice a single occupation supplies
-- twice the ordered-channel strength.
theorem equalLabels (d : Int) : d + d = 2*d := by omega

-- Pay for a tagged second photon from the sum of both shares.
theorem combinedSquare (x y a b : Int) :
    (x*b-y*a)*(x*b-y*a) =
      (x*x)*(b*b)+(y*y)*(a*a)-2*((x*b)*(y*a)) := by
  have u : x*b*(x*b) = x*x*(b*b) := by
    rw [Int.mul_assoc, ← Int.mul_assoc b x, Int.mul_comm b x, Int.mul_assoc x b b, ← Int.mul_assoc]
  have v : y*a*(y*a) = y*y*(a*a) := by
    rw [Int.mul_assoc, ← Int.mul_assoc a y, Int.mul_comm a y, Int.mul_assoc y a a, ← Int.mul_assoc]
  simp only [Int.sub_mul,Int.mul_sub]
  rw [u,v,Int.mul_comm (y*a) (x*b)]
  omega

theorem capExclusion (p k : Int) (h : 10*p > 11*k) :
    100*p > 101*k ∨ k < 0 := by omega
#print axioms equalLabels
#print axioms combinedSquare
#print axioms capExclusion
end Recoil
