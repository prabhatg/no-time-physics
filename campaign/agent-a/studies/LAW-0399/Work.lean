import Mathlib
namespace L399

-- Responses evaluated on first variations, so scalar multiples of I drop out.
noncomputable def bulk (r u m g : ℝ) := 3 * (m-g) / r * u

theorem sameBalls {B : Type*} (r u k lapse : B → ℝ) (m g : ℝ)
    (dictionary : ∀ i, k i = lapse i + bulk (r i) (u i) m g)
    (eq : ∀ i, k i = lapse i) :
    ∀ i, bulk (r i) (u i) m g = 0 := by
  intro i
  linarith [dictionary i,eq i]

theorem separation {B : Type*} (r u k lapse : B → ℝ) (m g : ℝ)
    (dictionary : ∀ i, k i = lapse i + bulk (r i) (u i) m g)
    (eq : ∀ i, k i = lapse i)
    (witness : ∃ i, 0 < r i ∧ u i ≠ 0) :
    g = m := by
  obtain ⟨i,hr,hu⟩ := witness
  have h := sameBalls r u k lapse m g dictionary eq i
  unfold bulk at h
  have z := (mul_eq_zero.mp h).resolve_right hu
  have a := (div_eq_zero_iff.mp z).resolve_right (ne_of_gt hr)
  linarith

-- c is the canonical lapse, b the surface variation, e the weighted
-- Einstein source in M^2 units. v is the ordinary three-volume variation.
noncomputable def entropy (r u m g c b e v M : ℝ) :=
    -e + 2*M*v/r + (c + 3*m/r*u) - g*b
noncomputable def source (r u g c b : ℝ) := c + g*(3/r*u-b)

theorem balance (r u m g c b e v M : ℝ) :
    entropy r u m g c b e v M =
      source r u g c b - e + bulk r u m g + 2*M*v/r := by
  unfold entropy source bulk
  simp only [div_eq_mul_inv]
  ring

theorem strictEquilibrium (r u m g c b e M : ℝ) (hr : 0 < r) (hu : u ≠ 0)
    (einstein : source r u g c b = e)
    (stationary : entropy r u m g c b e 0 M = 0) : g = m := by
  rw [balance,einstein] at stationary
  have z : bulk r u m g = 0 := by simpa using stationary
  unfold bulk at z
  have h := (div_eq_zero_iff.mp ((mul_eq_zero.mp z).resolve_right hu)).resolve_right (ne_of_gt hr)
  linarith

theorem changedConstraint (r u m g c b e v M : ℝ)
    (einstein : source r u g c b = e)
    (newVol : 2*M*v + 3*(m-g)*u = 0) :
    entropy r u m g c b e v M = 0 := by
  rw [balance,einstein,sub_self,zero_add]
  unfold bulk
  rw [div_mul_eq_mul_div, ← add_div]
  rw [add_comm, newVol, zero_div]

theorem compensated (r u m g c b e M : ℝ)
    (einstein : source r u g c b = e) :
    entropy r u m g c b e 0 M - bulk r u m g = 0 := by
  rw [balance,einstein]
  simp

theorem blind (r m g c b e M : ℝ) (einstein : source r 0 g c b = e) :
    entropy r 0 m g c b e 0 M = 0 := by
  rw [balance,einstein]
  simp [bulk]

theorem sm (n : ℝ) : n * (1 - 6 * ((1:ℝ)/6)) + 45 - 4*12 = -3 := by ring
theorem fermions (f v : ℤ) : 0 < -3 + f - 4*v ↔ 4 + 4*v ≤ f := by omega

#print axioms sameBalls
#print axioms separation
#print axioms balance
#print axioms strictEquilibrium
#print axioms changedConstraint
#print axioms compensated
#print axioms blind
#print axioms sm
#print axioms fermions
end L399
