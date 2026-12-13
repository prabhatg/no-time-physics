import Std
namespace Receipt

-- The stem contains all prefix vertices preceding R0. Forgetting the
-- internal stem position only adds paths, which strengthens the cut proof.
inductive Site where
  | stem
  | rung (s : Bool) (j : Nat)
  deriving DecidableEq
open Site

inductive Forward : Site → Site → Prop where
  | wait : Forward stem stem
  | dock : Forward stem (rung false 0)
  | brake (j) : Forward (rung false j) (rung true j)
  | move (s j) (guard : j = 0 → s = true) : Forward (rung s j) (rung s (j+1))

def Edge (a b : Site) := Forward a b ∨ Forward b a
def depth : Site → Nat
  | stem => 0
  | rung _ j => j

theorem cut (a b : Site) (e : Edge a b) (lo : depth a = 0) (hi : depth b > 0) :
    a = rung true 0 ∧ b = rung true 1 := by
  rcases e with e|e <;> cases e <;> simp [depth] at *
  all_goals subst_vars; simp_all

theorem step (a b : Site) (e : Edge a b) : depth b ≤ depth a + 1 := by
  rcases e with e|e <;> cases e <;> simp [depth] <;> omega

inductive Walk : Site → List Site → Prop where
  | start : Walk stem []
  | next {a l b} : Walk a l → Edge a b → Walk b (a :: l)

theorem receipt {a l} (w : Walk a l) (h : 0 < depth a) : rung true 0 ∈ l := by
  induction w with
  | start => simp [depth] at h
  | @next a l b _ e ih =>
    by_cases ha : 0 < depth a
    · exact List.mem_cons_of_mem _ (ih ha)
    · simp [(cut a b e (by omega) h).1]

theorem crossed {a l} (w : Walk a l) (k : Nat) (h : k < depth a) :
    ∃ b ∈ l, depth b = k := by
  induction w with
  | start => simp [depth] at h
  | @next a l b _ e ih =>
    have := step a b e
    by_cases ha : k < depth a
    · obtain ⟨v,hv,hk⟩ := ih ha
      exact ⟨v,List.mem_cons_of_mem _ hv,hk⟩
    · exact ⟨a,by simp,by omega⟩

theorem reexcited : Walk (rung true 2)
    [rung false 2, rung false 1, rung true 1, rung true 0, rung false 0, stem] :=
  .next (.next (.next (.next (.next (.next .start (.inl .dock))
    (.inl (.brake 0))) (.inl (.move true 0 (by simp)))) (.inr (.brake 1)))
      (.inl (.move false 1 (by simp)))) (.inl (.brake 2))

variable {C E A : Type}
def reset (x : C × C × E) := (x.2.1,x.1,x.2.2)
theorem inverse (x : C × C × E) : reset (reset x) = x := rfl
theorem blank (x b : C) (e : E) : reset (x,b,e) = (b,x,e) := rfl
theorem commute (x : C × C × E) (f : E → E) :
    reset (x.1,x.2.1,f x.2.2) = ((reset x).1,(reset x).2.1,f (reset x).2.2) := rfl

theorem cost (u : A → C × E) (rev : ∀ x y, u x = u y → x = y)
    (b : C) (zero : ∀ x, (u x).1 = b) (x y : A) (h : (u x).2 = (u y).2) : x = y :=
  rev x y (Prod.ext ((zero x).trans (zero y).symm) h)

theorem noPrivateUndo (x y b : C) (e : E) (ne : x ≠ y) (f : C → C)
    (hx : f (reset (x,b,e)).1 = x) : f (reset (y,b,e)).1 ≠ y :=
  fun hy => ne (hx.symm.trans hy)

theorem energy (r k j : Nat) (ok : k ≤ r) (pass : r < 2*k) (bound : j ≤ r) :
    2*k-1+(2*r-2*k)+1+(r-j)+j = 3*r := by omega

theorem paid (r k : Nat) : 2*k > r ↔ 0 < 2*k ∧ r ≤ 2*k-1 := by omega
theorem loss (v missing wrong : Nat) (ok : missing+wrong ≤ v) :
    (v-missing-wrong)+wrong+missing=v := by omega
end Receipt
#print axioms Receipt.cut
#print axioms Receipt.step
#print axioms Receipt.receipt
#print axioms Receipt.crossed
#print axioms Receipt.reexcited
#print axioms Receipt.inverse
#print axioms Receipt.blank
#print axioms Receipt.commute
#print axioms Receipt.cost
#print axioms Receipt.noPrivateUndo
#print axioms Receipt.energy
#print axioms Receipt.paid
#print axioms Receipt.loss
