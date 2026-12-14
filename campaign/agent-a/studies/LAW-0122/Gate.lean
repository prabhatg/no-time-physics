import Std
namespace Gate

-- Any sequence of reversible edges transports a common internal label.
variable {S V : Type}
inductive Route (edge : S → S → Prop) (step : S → S → V → V) :
    S → V → S → V → Prop
  | idle (s v) : Route edge step s v s v
  | more {s t u v w} : Route edge step s v t w → edge t u →
      Route edge step s v u (step t u w)

theorem telescope {edge : S → S → Prop} {step : S → S → V → V}
    (W : S → V → V) (h : ∀ s t x, edge s t → step s t (W s x) = W t x)
    {s t : S} {a b : V} (r : Route edge step s a t b)
    (x : V) (init : a=W s x) : b=W t x := by
  induction r with
  | idle => exact init
  | more _ e ih => rw [ih init,h _ _ _ e]

theorem inverse (f g : V → V) (left : ∀ x, g (f x)=x)
    (W : V → V) (x : V) : g ((f ∘ W) x)=W x := left _

-- Closure of a record under an invertible return rule forbids
-- entry from the blank sector if every recorded state has a recorded antecedent.
theorem stable (f : S → S) (R : S → Prop)
    (inj : ∀ a b, f a=f b → a=b)
    (onto : ∀ y, R y → ∃ x, R x ∧ f x=y)
    (x : S) (blank : ¬R x) : ¬R (f x) := by
  intro h
  obtain ⟨a,ha,e⟩ := onto _ h
  exact blank ((inj _ _ e) ▸ ha)

theorem energy (k n w : Int) : k*w + (n-k)*w = n*w := by
  rw [Int.sub_mul]; omega

theorem counter (k r d : Int) (same : k=r) : k+d=r+d := by rw [same]

theorem recoil (p : Int) : (-p-p)+(p-(-p))=0 := by omega
theorem rotorEnergy (p : Int) : (-p)*(-p)=p*p := by rw [Int.neg_mul,Int.mul_neg,Int.neg_neg]
theorem axial (p u v : Int) : p*u+(-p)*v=p*(u-v) := by
  rw [Int.neg_mul,Int.mul_sub]; omega

-- Detection observability, using abstract motion A, linear combinations
-- encoded as predicates closed under A and addition.
def iter (A : V → V) (v : V) : Nat → V
 | 0 => v
 | n+1 => A (iter A v n)

theorem cyclic (A : V → V) (v : V) (P : V → Prop)
    (base : P v) (step : ∀ a, P a → P (A a)) (n : Nat) :
    P (iter A v n) := by
  induction n with
  | zero => exact base
  | succ _ ih => exact step _ ih

def invisible (A : V → V) (read : V → Int) (x : V) :=
  ∀ n, read (iter A x n)=0

theorem darkEigen (A : V → V) (read : V → Int) (x : V) (e : Int)
    (absent : read x=0)
    (eig : ∀ n, read (A (iter A x n)) = e * read (iter A x n)) :
    invisible A read x := by
  intro n
  induction n with
  | zero => exact absent
  | succ n ih => rw [iter,eig,ih,Int.mul_zero]

theorem brokenDark (A : V → V) (read : V → Int)
    (probe : V → V → Int) (sink zero : V)
    (adjoint : ∀ a b, probe (A a) b=probe a (A b))
    (endpoint : ∀ b, probe sink b=read b)
    (spans : ∀ b, (∀ n, probe (iter A sink n) b=0) → b=zero)
    (x : V) (nonzero : x≠zero) : ¬invisible A read x := by
  intro h
  apply nonzero
  apply spans
  suffices aux : ∀ n m, probe (iter A sink n) (iter A x m)=0 from fun n => aux n 0
  intro n
  induction n with
  | zero => intro m; rw [iter,endpoint,h m]
  | succ n ih => intro m; rw [iter,adjoint]; exact ih (m+1)

theorem ledger (n issued never good wrong revoked pending : Nat)
    (a : n=issued+never) (b : issued=good+wrong+revoked+pending) :
    n-good=never+wrong+revoked+pending := by omega
end Gate
#print axioms Gate.telescope
#print axioms Gate.inverse
#print axioms Gate.stable
#print axioms Gate.energy
#print axioms Gate.counter
#print axioms Gate.recoil
#print axioms Gate.rotorEnergy
#print axioms Gate.axial
#print axioms Gate.cyclic
#print axioms Gate.darkEigen
#print axioms Gate.brokenDark
#print axioms Gate.ledger
