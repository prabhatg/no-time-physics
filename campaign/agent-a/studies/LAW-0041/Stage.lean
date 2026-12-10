import Std

namespace Stage

/- LAW-0041. Integer masses share a common denominator. For uniform
   three-site marginals, t is one eighth of that denominator. We use
   only the marginal equalities, so the identities also hold for signed
   weights. This proves identifiability of commands, not their execution. -/

abbrev Law := Bool → Bool → Bool → Bool → Int

def triples (p : Law) (t : Int) : Prop :=
  (∀ b c d, p false b c d + p true b c d = t) ∧
  (∀ a c d, p a false c d + p a true c d = t) ∧
  (∀ a b d, p a b false d + p a b true d = t) ∧
  (∀ a b c, p a b c false + p a b c true = t)

def bit (b : Bool) : Int := if b then 1 else 0
def count (a b c d : Bool) : Int := bit a + bit b + bit c + bit d

-- When changing a bit from true to false the two masses sum to t.
theorem one_bit (f : Bool → Int) (t : Int) (sum : f false + f true = t)
    (x : Bool) : f x = if x then f true else t - f true := by
  cases x <;> simp <;> omega

theorem parity_mass {p : Law} {t : Int} (u : triples p t) (a b c d : Bool) :
    p a b c d = if count a b c d % 2 = 0 then p true true true true
                                         else t - p true true true true := by
  obtain ⟨u1, u2, u3, u4⟩ := u
  rw [one_bit (fun x => p x b c d) t (u1 b c d) a,
      one_bit (fun x => p true x c d) t (u2 true c d) b,
      one_bit (fun x => p true true x d) t (u3 true true d) c,
      one_bit (p true true true) t (u4 true true true) d]
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [count, bit] <;> omega

-- The stage calibration and offset bound are given. Marks and h are integers.
def mark (h e : Int) : Int := 40 + 3*h + e
def coarse (m : Int) : Int := (m - 39) / 6

-- The offset is unknown. Nearest calibrated mark recovers h exactly.
theorem fine_recovery (h e : Int) (lo : -1 ≤ e) (hi : e ≤ 1) :
    (mark h e - 40 + 1) / 3 = h := by
  unfold mark
  omega

theorem fine_unique (h j e e' : Int) (lo : -1 ≤ e) (hi : e ≤ 1)
    (lo' : -1 ≤ e') (hi' : e' ≤ 1) (same : mark h e = mark j e') : h = j := by
  have f := fine_recovery h e lo hi
  rw [same, fine_recovery j e' lo' hi'] at f
  exact f.symm

theorem coarse_pairs (h e : Int) (lo : -1 ≤ e) (hi : e ≤ 1) :
    coarse (mark h e) = h / 2 := by
  unfold coarse mark
  omega

theorem top_iff (h e : Int) (cap : h ≤ 4) (lo : -1 ≤ e) (hi : e ≤ 1) :
    coarse (mark h e) = 2 ↔ h = 4 := by
  rw [coarse_pairs h e lo hi]
  omega

-- There is one word in the top bin, so its measured mass is P(1111).
theorem top_word (a b c d : Bool) (e : Int) (lo : -1 ≤ e) (hi : e ≤ 1) :
    coarse (mark (count a b c d) e) = 2 ↔
      a = true ∧ b = true ∧ c = true ∧ d = true := by
  rw [coarse_pairs _ e lo hi]
  cases a <;> cases b <;> cases c <;> cases d <;> decide

-- Equality of the two laws on the top bin implies pointwise equality,
-- provided BOTH laws have the same uniform triple masses.
theorem top_identifies {p q : Law} {t e : Int} (up : triples p t) (uq : triples q t)
    (lo : -1 ≤ e) (hi : e ≤ 1)
    (same : ∀ a b c d, coarse (mark (count a b c d) e) = 2 → p a b c d = q a b c d) :
    p = q := by
  have anchor := same true true true true
    ((top_word _ _ _ _ e lo hi).mpr ⟨rfl, rfl, rfl, rfl⟩)
  funext a b c d
  rw [parity_mass up a b c d, parity_mass uq a b c d, anchor]

end Stage
