import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Bridge

-- t = sqrt(1+Y), k = local amplitude scale at the end of the crossover.
theorem root_cap (t Y a k : ℝ) (ht : 0 < t) (he : t^2=1+Y)
    (ha : a ≤ 0.000001) (hk : k^2 ≤ 1/10^14)
    (he' : (Y-a)^2 ≤ 1.1*t*k^2) : t < 1.000004 := by
  by_contra! hn
  have h1 : 0.000006*t ≤ Y-a := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hn) (show 0 ≤ t+1 by linarith)]
  have h2 := mul_self_le_mul_self (show 0 ≤ 0.000006*t by positivity) h1
  nlinarith only [h2,he',mul_le_mul_of_nonneg_left hk ht.le,
    mul_nonneg (sub_nonneg.mpr hn) ht.le,ht]

theorem cold_box (t Y a V b k : ℝ) (ht : 0 < t) (he : t^2=1+Y)
    (ha : a ≤ 0.000001) (hk : k^2 ≤ 1/10^14)
    (hx : (Y-a)^2 ≤ 1.1*t*k^2) (hv : (V-b)^2 ≤ 1.1*t^3*k^2) :
    (Y-a)^2 ≤ (1.05*k)^2 ∧ (V-b)^2 ≤ (1.05*k)^2 := by
  have cap := root_cap t Y a k ht he ha hk hx
  have cube : t^3 ≤ 1.000004^3 := by gcongr
  constructor
  · nlinarith [mul_le_mul_of_nonneg_right cap.le (sq_nonneg k),sq_nonneg k]
  · nlinarith [mul_le_mul_of_nonneg_right cube (sq_nonneg k),sq_nonneg k]

-- q is shared by all T. A linear contrast inherits its endpoint inequalities.
theorem affine (x y q r : ℝ) (h : -1 ≤ q) (g : q ≤ 1)
    (a : x-y ≤ r) (b : x+y ≤ r) : x+q*y ≤ r := by
  nlinarith [mul_le_mul_of_nonneg_left a (sub_nonneg.mpr g),
             mul_le_mul_of_nonneg_left b (show 0 ≤ 1+q by linarith)]

theorem separation (x y s t : ℝ) (h : x-1.46*y ≤ 0.004)
    (g : 0.021 ≤ s-1.46*t) :
    0.0069 < |x-s| ∨ 0.0069 < |y-t| := by
  by_contra! bad
  obtain ⟨a,b⟩ := abs_le.mp bad.1
  obtain ⟨c,d⟩ := abs_le.mp bad.2
  linarith

theorem energy (L d b h f j g l' d' b' : ℝ)
    (vac : l'= -j) (matter : d'=j-(3*h+g)*d)
    (bath : b'=g*d-h*(4*b-f)) :
    l'+d'+b'=h*(4*L+d+f-4*(L+d+b)) := by linarith

theorem entropy (h b f S T V g d ds : ℝ) (e : S*T= (4*b-f)/3)
    (a : T*ds=g*d-h*(4*b-f)) :
    T*(ds*V+3*h*S*V)=g*d*V := by
  linarith [congrArg (fun r : ℝ => r*V) a, congrArg (fun r : ℝ => 3*h*r*V) e]

theorem rankOne (a b : ℝ) : a^2*b^2-(a*b)^2=0 := by ring

#print axioms root_cap
#print axioms cold_box
#print axioms affine
#print axioms separation
#print axioms energy
#print axioms entropy
#print axioms rankOne
end Bridge
