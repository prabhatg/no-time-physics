import Mathlib.Data.Complex.BigOperators
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace WalkGauge
open Complex
variable {V : Type}
def ward (a b : V → ℂ) (K d : V → V → ℂ) :=
  ∀ x y, d x y = I * (a x - b y) * K x y

-- A unit-charge elementary transport y→x multiplied by fixed spin amplitude.
theorem link (A L c : V → V → ℂ) (a b : V → ℂ)
    (h : ∀ x y, A x y = I * (a x - b y) * L x y) :
    ward a b (fun x y => c x y * L x y) (fun x y => c x y * A x y) := by
  intro x y
  dsimp only
  rw [h]; ring

theorem localCoin (a : V → ℂ) (K : V → V → ℂ)
    (supp : ∀ x y, a x ≠ a y → K x y = 0) :
    ward a a K (fun _ _ => 0) := by
  intro x y
  dsimp only
  by_cases h : a x = a y
  · simp [h]
  · simp [supp x y h]

theorem add (a b : V → ℂ) (P dP Q dQ : V → V → ℂ)
    (hp : ward a b P dP) (hq : ward a b Q dQ) :
    ward a b (fun x y => P x y + Q x y) (fun x y => dP x y + dQ x y) := by
  intro x y
  dsimp only
  rw [hp x y,hq x y]; ring

theorem chain [Fintype V] (a b c : V → ℂ) (P dP Q dQ : V → V → ℂ)
    (hp : ward a b P dP) (hq : ward b c Q dQ) :
    ward a c (fun x y => ∑ z, P x z * Q z y)
      (fun x y => ∑ z, (dP x z * Q z y + P x z * dQ z y)) := by
  intro x y
  dsimp only
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro z _
  rw [hp x z,hq z y]
  ring

theorem adjoint (a b : V → ℂ) (P dP : V → V → ℂ)
    (ha : ∀ x, star (a x) = a x) (hb : ∀ x, star (b x) = b x)
    (hp : ward a b P dP) :
    ward b a (fun x y => star (P y x)) (fun x y => star (dP y x)) := by
  intro x y
  dsimp only
  rw [hp y x, star_mul, star_mul, star_sub, ha, hb]
  have h : star I = -I := by exact conj_I
  rw [h]; ring

theorem loop (a : V → ℂ) (K d : V → V → ℂ) (h : ward a a K d) (x : V) :
    d x x = 0 := by
  rw [h x x]; simp

theorem pairedTrace (all sea : ℂ) (paired : all - sea = sea)
    (traceless : all = 0) : sea = 0 := by
  rw [traceless,zero_sub] at paired
  have h : (2:ℂ)*sea = 0 := by rw [two_mul]; exact neg_eq_iff_add_eq_zero.mp paired
  exact (mul_eq_zero.mp h).resolve_left (by norm_num)

theorem gradingBreak (s : ℝ) (nonzero : s ≠ 0) : s ≠ -s := by
  intro h
  apply nonzero
  linarith
end WalkGauge
#print axioms WalkGauge.link
#print axioms WalkGauge.localCoin
#print axioms WalkGauge.add
#print axioms WalkGauge.chain
#print axioms WalkGauge.adjoint
#print axioms WalkGauge.loop
#print axioms WalkGauge.pairedTrace
#print axioms WalkGauge.gradingBreak
