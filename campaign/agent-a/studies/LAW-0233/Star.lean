import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
namespace Star
-- Flat linearized Einstein bilinear (kinetic and spatial) on each component.
theorem flatEinstein (r h e o : ℝ) :
 (1-r)/2*((h+r*e+o)^2+(h+r*e-o)^2)+r*(h-(1-r)*e)^2 =
 h^2 + (1-r)*r*e^2 + (1-r)*o^2 := by ring

-- Polarize for every Lorentz component contraction, including the trace subtraction.
theorem flatLinks (r h e o : ℝ) :
 (1-r)/2 * (((h+r*e+o)-(h-(1-r)*e))^2 +
             ((h+r*e-o)-(h-(1-r)*e))^2) = (1-r)*(e^2+o^2) := by ring

theorem flatSpectrum (r a b : ℝ) (hr : r ≠ 0) (hp : 1-r ≠ 0)
 (he : (1-r)*r*a=1-r) (ho : (1-r)*b=1-r) : a=1/r ∧ b=1 := by
 constructor
 · apply (eq_div_iff hr).2
   apply mul_left_cancel₀ hp
   linear_combination he
 · apply mul_left_cancel₀ hp
   linear_combination ho

-- Relative vector squared frequency matrix is q²I + I + c 11ᵀ.
theorem vectorFlat (r k e o : ℝ) (hr : r ≠ 0) :
 (k^2+1)*(e+o) + ((1-r)/(2*r))*((e+o)+(e-o)) =
 (k^2+1/r)*e+(k^2+1)*o := by field_simp; ring

theorem scalarFlat (c a b : ℝ) :
 let y : ℝ := 1
 let w : ℝ := 1
 let x : ℝ := 0
 let D : ℝ := 0
 let K := y^2/w*(3+2*D/y)*(a^2+b^2)+3*c*(y^2*a+y^2*b)^2
 let G := y^2*w*(3-(4*x-2*D/w)/(3*y))*(a^2+b^2)+
          c*(4*w-1)*(y^2*a+y^2*b)^2
 K = G ∧ K = 3*(a^2+b^2)+3*c*(a+b)^2 := by
 dsimp
 constructor <;> ring

theorem minor (a b d x y : ℝ) :
 a*(a*x^2+2*b*x*y+d*y^2)=(a*x+b*y)^2+(a*d-b^2)*y^2 := by ring

theorem pivot (a b d x y : ℝ) (ha : 0 < a) (hd : 0 < a*d-b^2)
 (hne : x ≠ 0 ∨ y ≠ 0) : 0 < a*x^2+2*b*x*y+d*y^2 := by
 apply pos_of_mul_pos_right _ (le_of_lt ha)
 rw [minor]
 by_cases h : y = 0
 · subst y
   have hx : x ≠ 0 := hne.resolve_right (by simp)
   simpa using sq_pos_of_ne_zero (mul_ne_zero ha.ne' hx)
 · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hd (sq_pos_of_ne_zero h))

theorem auxElimination (t z v a b c : ℝ) (hc : c ≠ 0) :
 (a-t)*z^2 + 2*b*z*v + c*v^2 =
 c*(v+b*z/c)^2 - (b^2/c-a+t)*z^2 := by field_simp; ring

theorem allMomenta (s u v q : ℝ) (hs : 0 < s) (hu : 0 < u) (hv : 0 < v) :
 0 < s + q^2*u + q^4*v :=
 add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg hs (mul_nonneg (sq_nonneg _) hu.le))
  (mul_nonneg (sq_nonneg (q^2) |>.trans_eq (by ring)) hv.le)

theorem calibration (H2 dH : ℝ) (h : H2 ≠ 0) :
 (12*H2+6*dH)/(3*H2)=4+2*dH/H2 := by field_simp; ring

-- Arbitrary record types may include counts, two independent echoes and mode labels.
theorem anyReadout {Record Output : Type} (readout : Record → Output)
 (a b : Record) (h : a=b) : readout a = readout b := congrArg readout h
theorem sameLaw {R O : Type} (P Q : (R → Prop) → ℝ)
 (h : ∀ E, P E = Q E) (f : R → O) (test : O → Prop) :
 P (fun t => test (f t)) = Q (fun t => test (f t)) := h _
theorem density (n a b c : ℝ) (hc : c ≠ 0) :
 n*a*b^3 = (n/c^4)*(c*a)*(c*b)^3 := by field_simp; ring

#print axioms flatEinstein
#print axioms flatLinks
#print axioms flatSpectrum
#print axioms vectorFlat
#print axioms scalarFlat
#print axioms minor
#print axioms pivot
#print axioms auxElimination
#print axioms allMomenta
#print axioms calibration
#print axioms anyReadout
#print axioms sameLaw
#print axioms density
end Star
namespace Star
-- Canonical equations after the constraint pair fixes Z, with terms linear in
-- coordinates absorbed into the definitions of the two sources.
theorem regular (a b c f g : ℝ) (h : a*c-b^2 ≠ 0) :
 let x := (c*f-b*g)/(a*c-b^2)
 let y := (a*g-b*f)/(a*c-b^2)
 a*x+b*y=f ∧ b*x+c*y=g := by
 dsimp
 constructor <;> field_simp <;> ring
#print axioms regular
end Star
