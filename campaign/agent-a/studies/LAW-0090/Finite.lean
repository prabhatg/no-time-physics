import Std
namespace FiniteRecord
-- The diagonal of a unitary transition law gives squared entries with
-- unit row and column sums. Sum those identities over the record block.
theorem flux (reserve inside enters leaves : Nat)
    (rows : inside + enters = reserve) (cols : inside + leaves = reserve) :
    enters = leaves := by omega
theorem cannotLatch (n internal incoming outgoing : Nat)
    (r : internal+incoming=n) (c : internal+outgoing=n)
    (closed : outgoing=0) : incoming=0 := by omega
-- Finite-dimensional reversible movement of a record subspace. An invariant
-- subspace with surjective restriction cannot be entered from outside.
theorem noWrite {A : Type} (U : A → A) (marked : A → Prop)
    (inj : ∀ a b, U a = U b → a=b)
    (onto : ∀ y, marked y → ∃ z, marked z ∧ U z = y)
    (x : A) (h : marked (U x)) : marked x := by
  obtain ⟨z, hz, he⟩ := onto (U x) h
  rw [← inj z x he]
  exact hz
-- A dimension-independent positive-return identity for a nonnegative table.
theorem zeroTerms (xs : List Nat) (h : xs.sum=0) : ∀ x ∈ xs, x=0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [List.sum_cons] at h
    intro x hx
    rcases List.mem_cons.mp hx with e|e
    · omega
    · exact ih (by omega) x e
theorem emptyInput (xs : List Nat) (n internal outgoing : Nat)
    (r : internal+xs.sum=n) (c : internal+outgoing=n)
    (closed : outgoing=0) : ∀ x ∈ xs, x=0 :=
  zeroTerms xs (cannotLatch n internal xs.sum outgoing r c closed)
-- Exact detector label energies
theorem release : (24:Nat)=16+8 ∧ (16:Nat)=8+8 := by decide
theorem bare (unreleased flight latch reservoir : Nat)
    (partition : unreleased+flight+latch+reservoir=3) :
    8*unreleased + 8*flight + 6*(latch+reservoir)+2*latch+2*reservoir=24 := by omega
theorem recoil (p : Int) : p + (-p)=0 := by omega
theorem kinetic (p : Int) : 2*(p*p)+p*p=3*(p*p) := by omega
theorem uncompute (x : Bool) : ((x ^^ true) ^^ true)=x := by cases x <;> decide
-- Product of the four preassigned setting parities is positive.
def term (r a b c : Bool) := r ^^ a ^^ b ^^ c
theorem parity (r a b c d e f : Bool) :
    (term r a c e ^^ term r a d f ^^ term r b c f ^^ term r b d e)=false := by
  revert r a b c d e f
  decide
def sgn (x : Bool) : Int := if x then -1 else 1
theorem fourTerms (a b c d : Bool) (h : (a ^^ b ^^ c ^^ d)=false) :
    let t := sgn a - sgn b - sgn c - sgn d
    t=2 ∨ t= -2 := by
  revert a b c d
  decide
theorem bounded (r a b c d e f : Bool) :
    let t := sgn (term r a c e) - sgn (term r a d f) - sgn (term r b c f) - sgn (term r b d e)
    t=2 ∨ t= -2 := fourTerms _ _ _ _ (parity r a b c d e f)
theorem aggregate (xs : List Int) (h : ∀ x ∈ xs, -2 ≤ x ∧ x ≤ 2) :
    -2*(xs.length:Int) ≤ xs.sum ∧ xs.sum ≤ 2*(xs.length:Int) := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (by intro v hv; exact h v (List.mem_cons_of_mem x hv))
    simp only [List.sum_cons,List.length_cons, Int.natCast_add, Int.natCast_one]
    omega
theorem errors (a b c d u : Int)
    (h1 : -u≤a ∧ a≤u) (h2 : -u≤b ∧ b≤u) (h3 : -u≤c ∧ c≤u) (h4 : -u≤d ∧ d≤u) :
    -4*u≤a-b-c-d ∧ a-b-c-d≤4*u := by omega
-- Star symmetry: initially equal terminal values remain equal under
-- any common affine update, and an orthogonal vector has zero sum.
theorem symmetry (x y a b : Int) (h : x=y) : a*x+b=a*y+b := by rw [h]
theorem dark (x y z u v w t k : Int) (h : x+y+z+u+v+w+t=0) :
    k*x+k*y+k*z+k*u+k*v+k*w+k*t=0 := by
  simp only [← Int.mul_add,h,Int.mul_zero]
theorem dims : (7:Nat) - 1 = 6 := by decide
end FiniteRecord

namespace FiniteRecord
-- Sum blocks of a nonnegative table with common integer denominator.
def block (xs ys : List Nat) (w : Nat → Nat → Nat) : Nat :=
  (xs.map fun i => (ys.map (w i)).sum).sum
theorem splitMap (xs : List Nat) (f g : Nat → Nat) :
    (xs.map (fun i => f i + g i)).sum = (xs.map f).sum + (xs.map g).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    omega
theorem appendSum (p q : List Nat) : (p++q).sum = p.sum + q.sum := by
  induction p with
  | nil => simp
  | cons a p ih => simp [ih,Nat.add_assoc]
theorem splitRows (p q r : List Nat) (w : Nat → Nat → Nat) :
    block (p++q) r w = block p r w + block q r w := by
  simp [block,appendSum]
theorem splitCols (p q r : List Nat) (w : Nat → Nat → Nat) :
    block p (q++r) w = block p q w + block p r w := by
  simp only [block,List.map_append,appendSum]
  exact splitMap p (fun i => (q.map (w i)).sum) (fun i => (r.map (w i)).sum)
theorem noOneWayBlock (ready marked : List Nat) (w : Nat → Nat → Nat)
    (balance : block marked (marked++ready) w = block (marked++ready) marked w)
    (permanent : block ready marked w = 0) : block marked ready w = 0 := by
  rw [splitCols,splitRows,permanent] at balance
  omega
theorem everyEntryZero (ready marked : List Nat) (w : Nat → Nat → Nat)
    (balance : block marked (marked++ready) w = block (marked++ready) marked w)
    (permanent : block ready marked w = 0) (i j : Nat) (hi : i ∈ marked)
    (hj : j ∈ ready) : w i j = 0 := by
  have z := noOneWayBlock ready marked w balance permanent
  unfold block at z
  have a := zeroTerms _ z _ (List.mem_map_of_mem hi)
  exact zeroTerms _ a _ (List.mem_map_of_mem hj)
end FiniteRecord
