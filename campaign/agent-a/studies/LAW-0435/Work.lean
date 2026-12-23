import Mathlib
namespace L435

-- Multiplication by a unit conjugates the successor to a shift.
theorem scaledShift {R : Type*} [CommRing R] (a i : R) :
    a * (i + 1) = a * i + a := by ring

theorem invertible {R : Type*} [CommRing R] (a b i : R) (h : b*a=1) :
    b * (a*i) = i := by rw [← mul_assoc, h, one_mul]

theorem twoLayers {R : Type*} [CommRing R] (L i : R) :
    L - (0 - i) = i + L := by ring

theorem involution {R : Type*} [CommRing R] (L i : R) :
    L - (L-i) = i := by ring

theorem invariantCost {X : Type*} (c : X → ℝ) (p q : X → X)
    (hp : ∀ x, c (p x) ≤ c x) (hq : ∀ x, c (q x) ≤ c x)
    (x : X) (h : q (p x) = x) : c (p x) = c x := by
  have hz := hq (p x)
  rw [h] at hz
  exact le_antisymm (hp x) hz

-- Neutral mark register carried by a state of fixed charge.
def exchange {M : Type*} (z : (ℕ × M) × (ℕ × M)) :=
  ((z.1.1,z.2.2),(z.2.1,z.1.2))
theorem neutral {M : Type*} (z : (ℕ × M) × (ℕ × M)) :
    (exchange z).1.1 = z.1.1 ∧ (exchange z).2.1 = z.2.1 ∧
    (exchange z).2.2 = z.1.2 ∧ exchange (exchange z) = z := by
  exact ⟨rfl,rfl,rfl,rfl⟩

theorem noBound (cost limit : ℝ) (h : ∀ D : ℝ, 0 < D → D ≤ limit * cost) :
    False := by
  have h1 := h (|limit * cost|+1) (by positivity)
  linarith [le_abs_self (limit * cost)]

theorem compensation (q d r : ℤ) : (q+d)+(r-d) = q+r := by ring

-- Finite bounds for the overlap of a charge distribution and its shift.
theorem gap (a b v s : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : |s*v| ≤ a+b) (k : ℝ) (h1 : a ≤ k) (h2 : b ≤ k) :
    s^2*v^2 ≤ 4*k^2 := by
  have hp : |s*v| ≤ 2*k := by linarith
  have ht : |s*v|^2 ≤ (2*k)^2 := by gcongr
  rw [sq_abs] at ht
  nlinarith

theorem varianceBound (s v var : ℝ)
    (h : s^2*v^2 ≤ 4*var*(1-v^2)) :
    (4*var+s^2)*v^2 ≤ 4*var := by linarith

theorem telescopeEnergy (u v a b : ℝ) :
    (b*u-a*v)^2 = b^2*u^2 + a^2*v^2 - 2*a*b*u*v := by ring

theorem sixMoves (x y z c : ℝ) :
    (2*x + 4*c*x) + (2*y + 4*c*y) + (2*z + 4*c*z) =
      (2+4*c)*(x+y+z) := by ring

theorem modeBudget (m M a b : ℝ) (hm : 0 < m)
    (h : a ≤ M^2 - b) (hb : M^2 ≤ m*b) :
    m*a ≤ (m-1)*M^2 := by
  nlinarith [mul_le_mul_of_nonneg_left h hm.le]

theorem dimensionCost (m e r s t : ℝ)
    (he : 0 ≤ e) (hm : 0 ≤ m) (h : r^2 ≤ m*e*s)
    (ht : s ≤ t) : r^2 ≤ m*e*t :=
  le_trans h (mul_le_mul_of_nonneg_left ht (mul_nonneg hm he))

theorem exchangeReadout (v : ℝ) :
    (1+v^2)/4-(1-v^2)/4 = v^2/2 := by ring

end L435
#print axioms L435.scaledShift
#print axioms L435.invertible
#print axioms L435.twoLayers
#print axioms L435.involution
#print axioms L435.invariantCost
#print axioms L435.neutral
#print axioms L435.noBound
#print axioms L435.compensation
#print axioms L435.gap
#print axioms L435.varianceBound
#print axioms L435.telescopeEnergy
#print axioms L435.sixMoves
#print axioms L435.modeBudget
#print axioms L435.dimensionCost
#print axioms L435.exchangeReadout
