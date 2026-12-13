import Std
open Std.Internal
namespace Channels
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000
-- Integer subunits with all volume factors absorbed.
def gap (a b : Int) := a-2*b
def shift (a b c h r k : Int) : Int × Int :=
  (a+4*c+4*r+2*k,b+c+h+2*r+k)
theorem tensorImmune (a b k : Int) : gap (a+2*k) (b+k)=gap a b := by
  unfold gap; omega
theorem reduced (a b c h r k : Int) :
    gap (shift a b c h r k).1 (shift a b c h r k).2=gap a b + 2*(c-h) := by
  unfold shift gap; simp; omega
theorem condition (a b c h r k : Int) :
    gap (shift a b c h r k).1 (shift a b c h r k).2=gap a b ↔ c=h := by
  rw [reduced]; omega
theorem alternate (a b c : Int) : a+4*c-4*(b+c)=a-4*b := by omega
theorem distinguish (a b c k : Int) :
    a+4*c=a+2*k → b+c=b+k → c=0 ∧ k=0 := by omega
theorem minimalSpinors : (4+4+2+2:Nat)>2*4 ∧ (4+2+2:Nat)=2*4 := by decide
theorem traceFree (a b x : Int) : a+x+(b-x)=a+b := by omega
theorem commonPhase (p s j : Int) : p+2*j-2*(s+j)=p-2*s := by omega

-- Determinant phase lifts under concatenation. Additivity is an analytical input.
def rel (l : List (Int × Int)) : Int := (l.map fun (a,b) => gap a b).sum
theorem appendPhase (l r : List (Int × Int)) : rel (l++r)=rel l+rel r := by
  induction l with
  | nil => simp [rel]
  | cons x l ih =>
    simp [rel] at *
    rw [ih, Int.add_assoc]
theorem permutation (l r : List (Int × Int)) (p : l.Perm r) : rel l=rel r := by
  induction p with
  | nil => rfl
  | cons x p ih => simp [rel] at *; rw [ih]
  | swap x y l => simp [rel]; omega
  | trans p q h k => exact Eq.trans h k
theorem allCells (l : List (Int × Int)) :
    rel (l.map fun (k,j) => (5*k+2*j,k+j))=3*(l.map Prod.fst).sum := by
  induction l with
  | nil => decide
  | cons x l ih =>
    obtain ⟨k,j⟩ := x
    simp [rel, gap] at *
    omega
theorem contraryPhases (k : Int) (p : k>0) : gap (5*k) k ≠ gap k k := by
  unfold gap; omega

-- Two-port, degenerate excitation gate. A held flag disables the exchange.
inductive Choice where | hold | low | high deriving DecidableEq
structure Ports where
  battery : Nat
  left : Nat
  right : Nat
deriving DecidableEq
def route : Choice → Ports → Ports
  | .hold, z => z
  | .low, z => ⟨z.left,z.battery,z.right⟩
  | .high,z => ⟨z.right,z.left,z.battery⟩
def energy (z : Ports) := z.battery+z.left+z.right
theorem passive (x : Choice) (z : Ports) : energy (route x z)=energy z := by
  cases x <;> simp [energy,route] <;> omega
theorem inverse (x : Choice) (z : Ports) : route x (route x z)=z := by
  cases x <;> rfl
theorem injective (x : Choice) (z w : Ports) (p : route x z=route x w) : z=w := by
  have h := congrArg (route x) p
  simpa [inverse] using h
theorem noFreePacket (x : Choice) : route x ⟨0,0,0⟩=⟨0,0,0⟩ := by cases x <;> rfl
theorem paid (x : Choice) (h : x≠.hold) (n : Nat) :
    (route x ⟨n,0,0⟩).battery=0 ∧
    (route x ⟨n,0,0⟩).left+(route x ⟨n,0,0⟩).right=n := by
  cases x <;> simp_all [route]
theorem distinguishWork (n : Nat) (p : n>0) :
    route .low ⟨n,0,0⟩ ≠ route .high ⟨n,0,0⟩ := by
  simp [route]; omega
theorem memoryCannotMerge {α : Type} (f : α → α) (g : α → α)
    (undo : ∀ x, g (f x)=x) (x y : α) (h : x≠y) : f x≠f y := by
  intro e
  exact h ((undo x).symm.trans ((congrArg g e).trans (undo y)))

#print axioms tensorImmune
#print axioms reduced
#print axioms condition
#print axioms alternate
#print axioms distinguish
#print axioms minimalSpinors
#print axioms traceFree
#print axioms commonPhase
#print axioms appendPhase
#print axioms permutation
#print axioms allCells
#print axioms contraryPhases
#print axioms passive
#print axioms inverse
#print axioms injective
#print axioms noFreePacket
#print axioms paid
#print axioms distinguishWork
#print axioms memoryCannotMerge
end Channels
