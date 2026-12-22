import Mathlib
namespace L422

-- A single junction with continuity and zero sum of outward currents.
theorem junction (a b c v : ℝ)
    (hc : (v-2*a)+(v-2*b)+(v-2*c)=0) :
    v-a = (-a+2*b+2*c)/3 := by linarith

theorem conserve (a b c : ℝ) :
    ((-a+2*b+2*c)/3)^2 + ((2*a-b+2*c)/3)^2 + ((2*a+2*b-c)/3)^2 =
      a^2+b^2+c^2 := by ring

-- Intertwining at one encounter suffices at every finite order.
theorem transfer {X Y : Type} (u : X → X) (v : Y → Y) (J : X → Y)
    (hj : ∀ x, v (J x) = J (u x)) (x : X) (n : ℕ) :
    v^[n] (J x) = J (u^[n] x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih, hj]

theorem observe {X Y Z : Type} (u : X → X) (v : Y → Y) (J : X → Y)
    (hj : ∀ x, v (J x) = J (u x)) (A : X → Z) (B : Y → Z)
    (hb : ∀ x, B (J x) = A x) (x : X) (n : ℕ) :
    B (v^[n] (J x)) = A (u^[n] x) := by
  rw [transfer u v J hj x n, hb]

-- Mixtures over a matched finite set of candidate devices.
theorem marginal {ι : Type} [Fintype ι] (p f g : ι → ℝ)
    (he : ∀ i, f i = g i) :
    (∑ i, p i * f i) = (∑ i, p i * g i) := by
  rw [funext he]

theorem odds (x y : ℝ) (he : x = y) (hy : y ≠ 0) : x/y = 1 := by
  rw [he, div_self hy]

theorem scale (a b t : ℝ) (ht : t ≠ 0) :
    (a*t-b*t)/t = a-b := by
  rw [← sub_mul, mul_div_cancel_right₀ _ ht]

-- If the hidden sheet is absent from the observed data there is one
-- common prediction for both targets, hence a minimax lower bound.
theorem indist (a b x e : ℝ) (ha : |x-a| ≤ e) (hb : |x-b| ≤ e) :
    |a-b| ≤ 2*e := by
  rw [abs_le] at ha hb ⊢
  constructor <;> linarith

theorem parity (x y : ℝ) : (x+y)^2 + (x-y)^2 = 2*(x^2+y^2) := by ring

theorem hidden (a b u v : ℝ) :
    (a+b)*(u+v)+(a-b)*(u-v)=2*(a*u+b*v) := by ring

-- Two-point origin test, TV bound with a common component of weight q.
theorem power (q r s t : ℝ) (hq : q ≤ 1) (hs : s ≤ 1) (ht : 0 ≤ t) :
    (q*r+(1-q)*s)-(q*r+(1-q)*t) ≤ 1-q := by
  have h := mul_le_mul_of_nonneg_left (show s-t ≤ 1 by linarith) (sub_nonneg.mpr hq)
  nlinarith

-- The volume lemma assumes disjoint balls already proved geometrically.
theorem pack (N d r : ℝ) (hd : 0 < d)
    (h : N*(d/2)^3 ≤ (r+d/2)^3) : N ≤ (1+2*r/d)^3 := by
  have he : (1+2*r/d)^3 * (d/2)^3 = (r+d/2)^3 := by
    rw [← mul_pow]
    congr 1
    field_simp
    <;> ring
  rw [← he] at h
  exact le_of_mul_le_mul_right h (by positivity)

end L422
#print axioms L422.junction
#print axioms L422.conserve
#print axioms L422.transfer
#print axioms L422.observe
#print axioms L422.marginal
#print axioms L422.odds
#print axioms L422.scale
#print axioms L422.indist
#print axioms L422.parity
#print axioms L422.hidden
#print axioms L422.power
#print axioms L422.pack
