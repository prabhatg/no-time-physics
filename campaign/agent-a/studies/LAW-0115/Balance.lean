import Std
namespace Balance
-- Signed quantities in common integer units. Products represent cleared denominators.
theorem port (l r z : Int) :
    (l+z)*(l+z)+(r+z)*(r+z)-l*l-r*r = 2*z*(l+r+z) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_assoc,Int.mul_comm l z,Int.mul_comm r z]
  omega

theorem midpoint (x y v w : Int) :
    (x+y)*(y-x)+(v+w)*(w-v) = y*y+w*w-x*x-v*v := by
  simp only [Int.mul_sub,Int.add_mul,Int.mul_comm y x,Int.mul_comm w v]
  omega

structure State where
  material : Int
  inside : Int
  escaped : Int

def total (s : State) := s.material + s.inside + s.escaped
def advance (s : State) (z : Int × Int) : State :=
  ⟨s.material-z.1, s.inside+z.1-z.2, s.escaped+z.2⟩
theorem ledger (s : State) (xs : List (Int × Int)) :
    total (xs.foldl advance s) = total s := by
  induction xs generalizing s with
  | nil => rfl
  | cons z zs ih =>
    rw [List.foldl_cons, ih]
    unfold total advance
    dsimp
    omega
theorem noFeedback (a b c d : Int) (h : a+b+c=a+(b+d)+c) : d=0 := by omega

-- For each orbit under cubic symmetry, a,b,c are weights per axis in units of 1/s.
-- Normalization, <x²y²>=1/5 and <x²y²z²>=1/35, all cleared.
theorem thirteen (a b c s : Int)
    (mass : 3*a+4*b+6*c=3*s) (four : 40*b+45*c=18*s) (six : 140*b=27*s) :
    7*a=2*s ∧ 35*c=8*s := by omega
theorem seven (a b s : Int)
    (mass : 3*a+4*b=3*s) (four : 40*b=18*s) : 5*a=2*s ∧ 20*b=9*s := by omega
theorem missingFace (b s : Int) (h : s>0)
    (four : 40*b=18*s) (six : 140*b=27*s) : False := by omega
theorem opposite (x y z : Int) : (x-y)+((z-x)+(y-z))=0 := by omega

-- Unique quiet direction for bounded error in the tensor difference.
theorem quiet (lim clean dirty m : Int) (a : -lim ≤ clean)
    (b : clean ≤ lim) (c : m > 2*lim ∨ m < -2*lim)
    (d : -lim ≤ dirty-m) (e : dirty-m ≤ lim) :
    dirty > clean ∧ dirty > -clean ∨ dirty < clean ∧ dirty < -clean := by omega

-- Normalize the squared threshold to parts per million. t is 2n+1 in tenths.
def test (x t : Nat) : Bool :=
  decide (100*x*(3000000-x)^2 > 4*1000000*(1000000-x)^2*t^2)
def brackets (x t : Nat) := (!test x t) && test (x+1) t
theorem thresholds : brackets 280176 10 && brackets 348084 12 &&
    brackets 435762 15 && brackets 546547 20 && brackets 681045 30 := by decide +kernel
-- Monotonicity of eta(3-eta)^2 on the physical interval via the complementary coordinate.
theorem complementary (u s : Int) :
    (s-u)*((2*s+u)*(2*s+u)) = 4*(s*(s*s))-u*(u*(3*s+u)) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add,Int.add_mul,Int.mul_assoc,
    Int.mul_left_comm s 2,Int.mul_left_comm u 2,Int.mul_left_comm u 3,Int.mul_left_comm s u,Int.mul_comm s u]
  omega
-- Finite scaled version of monotonicity of the two loss terms.
theorem scaled (u v s t : Nat) (h : u ≤ v) :
    u*u*(3*s+u)+u*u*t ≤ v*v*(3*s+v)+v*v*t := by
  exact Nat.add_le_add (Nat.mul_le_mul (Nat.mul_le_mul h h) (Nat.add_le_add_left h _))
    (Nat.mul_le_mul (Nat.mul_le_mul h h) (Nat.le_refl _))
-- A stored alternative leaves a diagonal characteristic sum unchanged.
def pairing (xs : List (Int × Int × Int)) : Int :=
  (xs.map fun w => w.1*w.2.1*w.2.2).sum
theorem diagonal (xs : List (Int × Int × Int))
    (norm : ∀ w ∈ xs, w.2.2 = 1) :
    pairing xs = (xs.map fun w => w.1*w.2.1).sum := by
  induction xs with
  | nil => rfl
  | cons h t ih =>
    have a := norm h (by simp)
    have b := ih (by intro w hw; exact norm w (by simp [hw]))
    unfold pairing at *
    simp only [List.map_cons,List.sum_cons,a,Int.mul_one,b]
#print axioms port
#print axioms midpoint
#print axioms ledger
#print axioms noFeedback
#print axioms thirteen
#print axioms seven
#print axioms missingFace
#print axioms opposite
#print axioms quiet
#print axioms thresholds
#print axioms complementary
#print axioms scaled
#print axioms diagonal
end Balance
