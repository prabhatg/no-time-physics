import Std
namespace Memory
-- A history after the last forward writing edge. Count every central
-- exchange (including any reverse exchanges), not arbitrary motion.
inductive Segment (a : Bool) : Nat → Nat → Bool → Prop
  | write : Segment a 1 0 a
  | side {k j b} : Segment a k j b → Segment a k j b
  | right {k j b} : Segment a k j b → Segment a (k+1) (j+1) b
  | left {k j b} : Segment a (k+1) j b → Segment a k (j+1) b

theorem retained {a b : Bool} {k j : Nat} (p : Segment a k j b) :
    a=b ∧ ∃ r : Nat, j+1=k+2*r := by
  induction p with
  | write => exact ⟨rfl,0,rfl⟩
  | side _ ih => exact ih
  | right _ ih =>
    obtain ⟨e,r,hr⟩ := ih
    exact ⟨e,r,by omega⟩
  | left _ ih =>
    obtain ⟨e,r,hr⟩ := ih
    exact ⟨e,r+1,by omega⟩

theorem before {a b : Bool} {n j : Nat} (p : Segment a n j b) :
    n-1 ≤ j := by
  obtain ⟨_,r,h⟩ := retained p
  omega

variable {V : Type}
-- W1 and its inverse may act on entangled inputs. The bridge operation
-- C here excludes the residual d^b scalar, which stays in the graph.
def post (W I C F : V → V) (x : V) := F (I (C (W x)))

theorem crossing (W I C : V → V) (inv : ∀ v, W (I v)=v) (x : V) :
    post W I C W x = C (W x) := inv _

theorem recross (W I C D : V → V) (inv : ∀ v, W (I v)=v)
    (undo : ∀ v, D (C v)=v) (x : V) : D (post W I C W x)=W x := by
  rw [crossing W I C inv, undo]

theorem transport (W I C F G U : V → V)
    (hop : ∀ v, U (F v)=G v) (x : V) :
    U (post W I C F x)=post W I C G x := hop _

theorem postSign (W I C F : V → V) (read : V → Bool)
    (i : ∀ v, read (I v)=read v) (f : ∀ v, read (F v)=read v)
    (x : V) : read (post W I C F x)=read (C (W x)) := by
  unfold post
  rw [f,i]

theorem cannotLog (C D : V → V) (count : V → Nat)
    (undo : ∀ v, D (C v)=v) (x : V) (h : count x < count (C x)) :
    count (D (C x)) < count (C x) := by rw [undo]; exact h

-- Scaled currents. Interior continuity suffices for all nested cuts.
theorem cuts (f : Nat → Int) (n : Nat) (terminal : Int)
    (last : f n=terminal) (node : ∀ j, 2 ≤ j → j<n → f j=f (j+1))
    (j : Nat) (lo : 2≤j) (hi : j≤n) : f j=terminal := by
  suffices aux : ∀ d k : Nat, k+d=n → 2≤k → f k=terminal from
    aux (n-j) j (by omega) lo
  intro d
  induction d with
  | zero => intro k e _; simp at e; rw [e,last]
  | succ d ih =>
    intro k e h
    rw [node k h (by omega)]
    exact ih (k+1) (by omega) (by omega)

theorem battery (n k w m q : Int) :
    (n-k)*w+k*w+(1-m)+m+(1-q)+q=n*w+2 := by rw [Int.sub_mul]; omega

theorem impulses (x y : Int) : (y-x)+(-y-(-x))=0 := by omega
theorem ratio (l : Int) : 8*l+(-l)=7*l := by omega
theorem ledger (n f r q t u a b : Nat)
    (p : n=f+r+q+t) (s : t=u+a+b) : n-a=f+r+q+u+b := by omega
end Memory
#print axioms Memory.retained
#print axioms Memory.before
#print axioms Memory.crossing
#print axioms Memory.recross
#print axioms Memory.transport
#print axioms Memory.postSign
#print axioms Memory.cannotLog
#print axioms Memory.cuts
#print axioms Memory.battery
#print axioms Memory.impulses
#print axioms Memory.ratio
#print axioms Memory.ledger
