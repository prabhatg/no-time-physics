import Std

namespace Witness

/- LAW-0042. All statements concern the all-extended, B-admitted cohort.
   Scale expected masses by any common denominator. N is total mass,
   i, s, d are intact, missed fourth exchange and downstream record damage.
   The labels W and V denote singlet tests on S1,S4 and S1,B4.
   w4 and v4 are four times the respective fresh singlet masses.
   v8 is EIGHT times the V mass after a retained W with both results pooled.

   Supplied physics: singlet/triplet projections are (I ∓ SWAP)/2, the
   state update uses these projections, fresh slots are independent and
   unpolarized, and original pairs have no singlet weight. This file proves
   the projection identity in scaled coordinates and the inference from
   those response laws. It does not prove the preparation or Born rule. -/

section Projection
variable {α : Type} (t : α → α) (rho : α → α → Int)

-- Four times an unnormalized projected matrix element. t permutes basis
-- indices by the swap in W. Real and imaginary parts obey the same identity.
def minus4 (x y : α) : Int :=
  rho x y - rho (t x) y - rho x (t y) + rho (t x) (t y)

def plus4 (x y : α) : Int :=
  rho x y + rho (t x) y + rho x (t y) + rho (t x) (t y)

-- Sum both recorded outcomes. The pooled state is the equal mixture of
-- the unchanged state and the state conjugated by SWAP.
theorem pooled (x y : α) :
    minus4 t rho x y + plus4 t rho x y =
    2 * (rho x y + rho (t x) (t y)) := by
  unfold minus4 plus4
  omega

-- Once pooled, further measurements of the same pair have no effect.
theorem pooled_invariant (inv : ∀ x, t (t x) = x) (x y : α) :
    minus4 t rho (t x) (t y) + plus4 t rho (t x) (t y) =
    minus4 t rho x y + plus4 t rho x y := by
  rw [pooled, pooled, inv x, inv y]
  omega
end Projection

-- On a three-qubit slice, w2 and v2 are twice the singlet projectors.
-- The fixed spectator indices of any larger tensor product are suppressed.
abbrev Slice := Bool → Bool → Bool → Int
def w2 (f : Slice) (a b c : Bool) : Int := f a b c - f b a c
def v2 (f : Slice) (a b c : Bool) : Int := f a b c - f c b a

-- W V W = W/4, so under the Born rule the joint probability of
-- two singlet flags is one quarter the probability of the first flag.
theorem overlap (f : Slice) : w2 (v2 (w2 f)) = w2 f := by
  funext a b c
  cases a <;> cases b <;> cases c <;> simp only [w2, v2] <;> omega

-- Slices ordered S1,S4,S2,B4. D acts on the last two indices.
-- Commutation alone establishes neither factorization nor independence.
abbrev Four := Bool → Bool → Bool → Bool → Int
def first2 (f : Four) (a b c d : Bool) : Int := f a b c d - f b a c d
def last2 (f : Four) (a b c d : Bool) : Int := f a b c d - f a b d c

theorem disjoint (f : Four) : first2 (last2 f) = last2 (first2 f) := by
  funext a b c d
  simp only [first2, last2]
  omega

-- On the exchanged half, V reads S4,B4. At least one is fresh and
-- independent in all three models, hence a singlet mass N/4.
def fresh (N i s d w4 v4 : Int) : Prop :=
  0 < N ∧ 0 ≤ i ∧ 0 ≤ s ∧ 0 ≤ d ∧ i+s+d = N ∧ w4 = s+d ∧ v4 = i+d

def ordered (N i s d w4 v8 : Int) : Prop :=
  ∃ v4, fresh N i s d w4 v4 ∧ v8 = v4 + N

theorem fresh_inverse {N i s d w4 v4 : Int} (h : fresh N i s d w4 v4) :
    i = N - w4 ∧ s = N - v4 ∧ d = w4 + v4 - N := by
  unfold fresh at h
  omega

theorem ordered_inverse {N i s d w4 v8 : Int} (h : ordered N i s d w4 v8) :
    i = N - w4 ∧ s = 2*N - v8 ∧ d = w4 + v8 - 2*N := by
  obtain ⟨v4, h, e⟩ := h
  have aux := fresh_inverse h
  omega

-- Necessary and sufficient admissibility of the two ordered marginals.
theorem ordered_range (N w4 v8 : Int) (pos : 0 < N) :
    (∃ i s d, ordered N i s d w4 v8) ↔
    w4 ≤ N ∧ v8 ≤ 2*N ∧ 2*N ≤ w4 + v8 := by
  constructor
  · rintro ⟨i,s,d,v4,h,e⟩
    unfold fresh at h
    omega
  · intro h
    refine ⟨N-w4, 2*N-v8, w4+v8-2*N, v8-N, ?_⟩
    unfold fresh
    omega

-- Using the fresh inverse on the ordered rates preserves i but attributes
-- half the slips to damage. Double the mass unit to avoid rounding.
theorem naive_alias {N i s d w4 v8 : Int} (h : ordered N i s d w4 v8) :
    fresh (2*N) (2*i) s (2*d+s) (2*w4) v8 := by
  obtain ⟨v4, h, e⟩ := h
  unfold fresh at *
  omega

theorem pure_slip_alias (N : Int) (pos : 0 < N) :
    ordered N 0 N 0 N N ∧ fresh (2*N) 0 N N (2*N) N := by
  have h : ordered N 0 N 0 N N := by
    refine ⟨0, ?_⟩
    unfold fresh
    omega
  exact ⟨h, by simpa using naive_alias h⟩

-- An unobserved fourth mechanism e is assumed to give the same two
-- marginals as damage. Only d+e is accessible. This claim is restricted
-- to these probes and does not constrain additional environment probes.
def extended (N i s d e w4 v8 : Int) : Prop :=
  0 ≤ d ∧ 0 ≤ e ∧ ordered N i s (d+e) w4 v8

theorem environment_alias (N : Int) (pos : 0 < N) :
    extended N 0 0 N 0 N (2*N) ∧ extended N 0 0 0 N N (2*N) := by
  have h : ordered N 0 0 N N (2*N) := by
    refine ⟨N, ?_⟩
    unfold fresh
    omega
  simp only [extended, Int.add_zero, Int.zero_add]
  exact ⟨⟨by omega, by omega, h⟩, ⟨by omega, by omega, h⟩⟩

end Witness
