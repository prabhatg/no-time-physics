import Mathlib
namespace L478
noncomputable section

def det3 (a b c x y z : ℝ) := (c-b)*x+(a-c)*y+(b-a)*z

theorem projection (a b c x y z B O S : ℝ) :
    det3 a b c (a*B+O+x*S) (b*B+O+y*S) (c*B+O+z*S) =
    det3 a b c x y z * S := by unfold det3; ring

theorem identical (a b c x y z B O S : ℝ) (h : a ≠ c) :
    ∃ d : ℝ, det3 a b c (a*B+O) (b*B+O+d) (c*B+O) =
                    det3 a b c x y z * S := by
  refine ⟨det3 a b c x y z * S / (a-c), ?_⟩
  have hn := sub_ne_zero.mpr h
  unfold det3
  field_simp
  <;> ring

theorem trace (x r : ℝ) :
    r*(x^2+2*x+2) - 2*r*(x+1) = r*x^2 := by ring

theorem spacing (A t : ℝ) :
    (A*t)^2 = A*(A*t^2) := by ring

theorem spread (A B s t : ℝ) :
    (A+B)*(A*s^2+B*t^2)-(A*s+B*t)^2=A*B*(s-t)^2 := by ring

theorem forceRatio (A k d : ℝ) :
    A*(k+d) - A*d = k*A := by ring

theorem chiral (p a e : ℝ) :
    (p-e*a)^2+(e*a)^2 = p^2 - 2*e*p*a+2*e^2*a^2 := by ring

theorem lightPole (e u : ℝ) :
    (1-u)*(2*e^2-u)-e^2 = u^2-(1+2*e^2)*u+e^2 := by ring

theorem mixingBound (e u a b : ℝ) (hu : 0 < u) (hu' : u < 1/2)
    (hp : (1-u)*(2*e^2-u) = e^2)
    (hm : (1-u)*a=e*b) (hn : a^2+b^2=1) :
    a^2 ≤ 2*u := by
  have h : a^2*(1-u)^2=e^2*b^2 := by
    calc
      _ = ((1-u)*a)^2 := by ring
      _ = _ := by rw [hm]; ring
  have hz : a^2*(1-u)^2*(1-2*u)=u*(1-u)*b^2 := by
    rw [h]
    have hc : e^2*(1-2*u)=u*(1-u) := by linarith
    rw [← hc]
    ring
  have hv : a^2*((1-u)^2+u^2)=u := by
    apply mul_left_cancel₀ (show (1-u) ≠ 0 by linarith)
    linear_combination hz + u*(1-u)*hn
  nlinarith [mul_nonneg (sq_nonneg a) (sq_nonneg (1-2*u))]

theorem shellLaw (x v w y : ℝ) (h : w=2*x*v) (k : y=2*x*w-v) :
    v*(y+v)=w^2 := by rw [k,h]; ring

theorem shellSpread (p q s t : ℝ) :
    (p+q)*(4*s^2*p+4*t^2*q)-(2*s*p+2*t*q)^2 = 4*p*q*(s-t)^2 := by ring

theorem rectangle (u v w d a b : ℝ) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : v^2=u*w) (hv' : v ≤ d) (hu : a ≤ u) (hw' : b ≤ w) (ha : 0 ≤ a) :
    a*b ≤ d^2 := by
  calc
    _ ≤ u*w := by nlinarith [mul_le_mul_of_nonneg_left hw' ha,
                              mul_le_mul_of_nonneg_right hu hw]
    _ = v^2 := h.symm
    _ ≤ _ := by nlinarith

end
end L478

#print axioms L478.projection
#print axioms L478.identical
#print axioms L478.trace
#print axioms L478.spacing
#print axioms L478.spread
#print axioms L478.forceRatio
#print axioms L478.chiral
#print axioms L478.lightPole
#print axioms L478.mixingBound
#print axioms L478.shellLaw
#print axioms L478.shellSpread
#print axioms L478.rectangle
