import Mathlib
namespace L429

-- spinless grand energy in J units; x is an absolute eigenvalue.
theorem squareCost (x : ℝ) :
    x^2/16 - x/2 + 1 = (x-4)^2/16 := by ring

theorem minCost (x : ℝ) :
    -1 ≤ x^2/16 - x/2 := by nlinarith [sq_nonneg (x-4)]

theorem minIff (x : ℝ) :
    x^2/16 - x/2 = -1 ↔ x = 4 := by
  constructor
  · intro h
    have hz : (x-4)^2=0 := by linarith [squareCost x]
    nlinarith
  · intro h; rw [h]; norm_num

theorem totalCost {I : Type*} (s : Finset I) (x : I → ℝ) :
    (∑ i ∈ s, (x i ^ 2/16 - x i/2)) + (s.card : ℝ) =
      ∑ i ∈ s, (x i - 4)^2/16 := by
  calc
    _ = ∑ i ∈ s, (x i ^ 2/16 - x i/2 + 1) := by simp [Finset.sum_add_distrib]
    _ = _ := Finset.sum_congr rfl (fun i _ => squareCost (x i))

theorem generalCost (t x : ℝ) (ht : 0 < t) :
    t*x^2/2-x/2 + 1/(8*t) = (2*t*x-1)^2/(8*t) := by
  field_simp
  <;> ring

theorem evenPowers {R : Type*} [Monoid R] (a c : R) (h : a*a=c) (n : ℕ) :
    a^(2*n)=c^n := by rw [pow_mul, sq, h]

theorem oddPowers {R : Type*} [Monoid R] (a c : R) (h : a*a=c) (n : ℕ) :
    a^(2*n+1)=c^n*a := by rw [pow_succ, evenPowers a c h]

theorem pairCube {R : Type*} [Ring R] (a b : R) (ha : a*a=16) (hb : b*b=16)
    (hc : a*b=b*a) : (a+b)^3=64*(a+b) := by
  calc
    _ = (a*a+a*b+b*a+b*b)*(a+b) := by noncomm_ring
    _ = 64*(a+b) := by
      rw [ha,hb,← hc]
      have h1 : a*b*a = 16*b := by rw [mul_assoc, ← hc, ← mul_assoc, ha]
      have h2 : a*b*b = a*16 := by rw [mul_assoc,hb]
      simp only [add_mul, mul_add, h1, h2]
      noncomm_ring

theorem residues (x : ℝ) :
    (16-x)/32 + 2*((16+x)/64) = 1 := by ring

theorem resolvent (e x : ℝ) :
    (16-x)/32 * (e^2-64) + (16+x)/64 * (e*(e-8)+e*(e+8)) =
      e^2 - 32 + 2*x := by ring

theorem bright (e u : ℝ) :
    e*(e^2-64)+u*(e^2-32+2*16) = e*(e^2+u*e-64) := by ring

theorem dark (e u : ℝ) :
    e*(e^2-64)+u*(e^2-32+2*(-16)) = (e+u)*(e^2-64) := by ring

theorem invert (e u x : ℝ) (hu : 0 < u)
    (h : e*(e^2-64)+u*(e^2-32+2*x)=0) :
    x = (32*u-u*e^2-e*(e^2-64))/(2*u) := by
  apply (eq_div_iff (by positivity : 2*u ≠ 0)).mpr
  linarith

theorem walkBound (x : ℝ) (hx : x^2 ≤ 16^2) (k : ℕ) :
    x^(2*(k+1)) ≤ x^2*(16^2)^k := by
  rw [pow_mul, pow_succ, mul_comm]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sq_nonneg x) hx k) (sq_nonneg x)

end L429
#print axioms L429.squareCost
#print axioms L429.minCost
#print axioms L429.minIff
#print axioms L429.totalCost
#print axioms L429.generalCost
#print axioms L429.evenPowers
#print axioms L429.oddPowers
#print axioms L429.pairCube
#print axioms L429.residues
#print axioms L429.resolvent
#print axioms L429.bright
#print axioms L429.dark
#print axioms L429.invert
#print axioms L429.walkBound
