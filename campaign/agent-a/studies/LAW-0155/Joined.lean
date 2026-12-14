import Std
namespace Joined

-- Arbitrary nonnegative multiplicities in a regular expansion on the split graph.
theorem bareUp (a b c d e : Nat)
    (first : a+c = 0) (third : b+d = 0) (fifth : e = 0) :
    a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 := by omega

theorem onlyMix (a b c d e f : Nat)
    (first : a+c = 0) (third : b+d = 0) (fifth : e = 1)
    (second : f+a+b+e = 1) :
    f = 0 ∧ a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 1 := by omega

-- A basis term in an alternating product in rank three must repeat an index.
theorem repeated (a b c d : Fin 3)
    (h : a ≠ b) (i : a ≠ c) (j : b ≠ c) :
    d = a ∨ d = b ∨ d = c := by
  omega

-- Exactness when a single target survives. A nonzero image fills it.
theorem pair (r h k : Nat) (target : r + h = 1) (source : r + k = 3) :
    (r = 0 ∧ h = 1 ∧ k = 3) ∨ (r = 1 ∧ h = 0 ∧ k = 2) := by omega

theorem kernelSize (rk n : Nat) (bound : rk ≤ 2) (rn : n+rk=3) :
    1 ≤ n ∧ (rk=2 → n=1) ∧ (rk=1 → n=2) ∧ (rk=0 → n=3) := by omega

-- Calculated over the integers, so these identities transport to characteristic zero.
def dot (a b c x y z : Int) := a*x+b*y+c*z
theorem commonKernel (a b c d e f : Int) :
    dot a b c (b*f-c*e) (c*d-a*f) (a*e-b*d) = 0 ∧
    dot d e f (b*f-c*e) (c*d-a*f) (a*e-b*d) = 0 := by
  simp only [dot, Int.mul_sub, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm]
  omega

def witness (a b c d e f x y z : Int) : Prop :=
  a*e-b*d ≠ 0 ∧ z ≠ 0 ∧ dot a b c x y z = 0 ∧ dot d e f x y z = 0
theorem seed155 :
    witness (-728369058797694) 5100070497811794 (-3123152671637448)
    (-8385301117409406) (-10012711199889294) (-3365667120516552)
    (-4517566643288820) 2213916259430416 4668867102077983 := by
  unfold witness
  decide +kernel
theorem seed15507 :
    witness (-25360363037841506) (-38253266035367888) (-372701801766944)
    (-15112000148869608) 110715016866659066 37244246552500228
    282916652448434176 (-194308416348069902) 692410196857576555 := by
  unfold witness
  decide +kernel

def det3 (a b c d e f g h i : Int) :=
  a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
theorem up (x y z w : Int) :
    det3 0 0 x 0 0 y z w 0 = 0 ∧ (0*0-2*(-2) : Int) = 4 := by
  simp [det3]
  <;> decide

-- If projection is exact on the target, a nonzero product stays nonzero.
theorem transport {A B : Type} [Zero A] [Zero B] (f : A → B)
    (inj : ∀ {a b}, f a = f b → a = b) (hz : f 0 = 0)
    (a : A) (h : a ≠ 0) : f a ≠ 0 := by
  intro eq
  exact h (inj (eq.trans hz.symm))

-- Distinct indices are necessary for a nonzero alternating component.
theorem hyperplane (a b c d e : Fin 4)
    (ab : a ≠ b) (ac : a ≠ c) (ad : a ≠ d) (bc : b ≠ c) (bd : b ≠ d) (cd : c ≠ d) :
    e = a ∨ e = b ∨ e = c ∨ e = d := by
  omega

-- Exactness at the center gives actual lifts if the next group vanishes.
theorem liftAll {A B C : Type} [Zero C] (i : A → B) (p : B → C)
    (ex : ∀ b, p b = 0 → ∃ a, i a = b) (empty : ∀ z : C, z = 0) :
    ∀ b, ∃ a, i a = b := by
  exact fun b => ex b (empty (p b))

#print axioms hyperplane
#print axioms liftAll
#print axioms bareUp
#print axioms onlyMix
#print axioms repeated
#print axioms pair
#print axioms kernelSize
#print axioms commonKernel
#print axioms seed155
#print axioms seed15507
#print axioms up
#print axioms transport
end Joined
