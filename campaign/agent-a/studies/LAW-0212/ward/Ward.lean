import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
namespace PhotonPair

-- Contraction of the two spinor line orderings. a,b stand for the
-- outer on-shell spinors (or projected leg maps), k for slash(k),
-- h for the other vertex, d,g for free inverse propagators.
theorem dirac {R : Type*} [Ring R] (a b k h d g s r : R)
    (hd : k*b = d*b) (hg : a*k = -(a*g)) (hs : s*d=1) (hr : g*r=1) :
    a*(h*s*k + k*r*h)*b = 0 := by
  have L : a*(h*s*k)*b = a*h*b := by
    calc
      _ = a*h*(s*(k*b)) := by simp only [mul_assoc]
      _ = a*h*(s*d*b) := by rw [hd, mul_assoc s d]
      _ = _ := by rw [hs, one_mul]
  have K : a*(k*r*h)*b = -(a*h*b) := by
    calc
      _ = a*k*r*h*b := by simp only [mul_assoc]
      _ = _ := by rw [hg, neg_mul, mul_assoc a g, hr, mul_one, neg_mul, neg_mul]
  rw [mul_add, add_mul, L, K, add_neg_cancel]

theorem scalar (d g v k : ℝ) (hd : d ≠ 0) (hg : g ≠ 0) :
    d * (v+2*k) / d + (-g) * v / g - 2*k = 0 := by
  field_simp
  ring

theorem twoPoles (e w : ℝ) (he : e ≠ 0) (hp : w-e ≠ 0) (hn : w+e ≠ 0) :
    (1/(w-e)-1/(w+e))/(2*e) = 1/((w-e)*(w+e)) := by
  field_simp
  ring

theorem transverse (k l : ℝ) : l*k - k*l = 0 := by ring

theorem trace (b x : ℝ) (h : 1-b^2*x^2 ≠ 0) :
    2 + (2-4*b^2*(1-x^2)/(1-b^2*x^2)) = 4*(1-b^2)/(1-b^2*x^2) := by
  field_simp
  ring

theorem mixed (a b c : ℝ) :
    (a+c)*a+(b+c)*b-(a*a+b*b)=c*(a+b) := by ring

theorem lift (a b c : ℝ) :
    (a+c)^2+(b+c)^2-(a^2+b^2)=2*c*(a+b)+2*c^2 := by ring

#print axioms dirac
#print axioms scalar
#print axioms twoPoles
#print axioms transverse
#print axioms trace
#print axioms mixed
#print axioms lift
end PhotonPair
