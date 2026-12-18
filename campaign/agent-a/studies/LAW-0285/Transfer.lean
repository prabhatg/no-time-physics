import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Transfer

-- t^0 at fixed K requires 8j = 2b. v is even, old masses and curvature cost powers.
theorem top (j b : ℕ) (h : 8*j = 2*b) (test : b=2 ∨ b=4 ∨ b=6) :
    j=1 ∧ b=4 := by omega
theorem fourClasses (a b c d : ℕ) (h : a+b+c+d=4)
    (ha : a≤1) (hb : b≤1) (hc : c≤1) (hd : d≤1) :
    a=1 ∧ b=1 ∧ c=1 ∧ d=1 := by omega
theorem window (s : ℕ) (N : ℕ) (h : 4*s+16≤N) :
    2*(2*s+7)+1 < N := by omega
theorem balanced (red blue : ℕ) (h : red+blue=4) (e : red=blue) :
    red=2 ∧ blue=2 := by omega

def Positive (a c d : ℝ) := ∀ x y : ℝ, 0 ≤ a*x^2+2*c*x*y+d*y^2

theorem nullOverlap (c d : ℝ) (h : Positive 0 c d) : c=0 := by
  by_contra ne
  have hp : 0 < c^2 := sq_pos_of_ne_zero ne
  have hx := h (-(d+1)) c
  have hd := h 0 1
  nlinarith [mul_nonneg (show 0 ≤ d by linarith) hp.le]

theorem schwarz (a c d : ℝ) (h : Positive a c d) : c^2 ≤ a*d := by
  have ha : 0 ≤ a := by simpa using h 1 0
  rcases ha.eq_or_lt with e|p
  · subst a
    rw [nullOverlap c d h]
    simp
  · apply le_of_mul_le_mul_left _ p
    nlinarith [h (-c) a]

theorem stableFailure (a c d m : ℝ) (ha : a≤m) (hd : d≤m)
    (gap : 2*m < 2*c ∨ 2*m < -(2*c)) : ¬Positive a c d := by
  intro h
  rcases gap with h1|h2
  · linarith [h 1 (-1)]
  · linarith [h 1 1]

theorem signature (c : ℝ) (hc : c≠0) : (0:ℝ)*0-c^2 < 0 := by
  nlinarith [sq_pos_of_ne_zero hc]

-- Explicit control with probability u and nonzero amplitude r.
theorem staticControl (u r : ℝ) :
    (u*r^4)^2 = (u*r^2)*(u*r^6) := by ring
theorem controlPSD (u r : ℝ) (hu : 0≤u) :
    Positive (u*r^2) (u*r^4) (u*r^6) := by
  intro x y
  have h := mul_nonneg hu (sq_nonneg (r*x+r^3*y))
  nlinarith

-- Independent positivity for sign choices implies positivity of the sum.
theorem sumPSD (a c d e f g : ℝ) (h : Positive a c d) (i : Positive e f g) :
    Positive (a+e) (c+f) (d+g) := by
  intro x y
  linarith [h x y,i x y]
theorem signPair (x y u c : ℝ) (avg : x+y=2*u*c) (hu : 0<u) (hc : c≠0) :
    x≠0 ∨ y≠0 := by
  by_contra! hz
  have ne : 2*u*c≠0 := mul_ne_zero (by positivity) hc
  exact ne (by linarith [hz.1,hz.2])

theorem blindLink (a b : ℕ) (cap : a+b≤2) (left : a%2=0)
    (right : b%2=0) : a=0 ∨ b=0 := by omega
theorem oddLink (a b : ℕ) (cap : a+b≤2) (left : a%2=1)
    (right : b%2=1) : a=1 ∧ b=1 := by omega
theorem compensate (p q x y : ℝ) :
    ((p-q*x)*(p-q*y))^2 * ((p+q*x)*(p+q*y))^2 =
    ((p^2-q^2*x^2)*(p^2-q^2*y^2))^2 := by ring
theorem evenAverage (p q : ℝ) (h : p≠0 ∨ q≠0) : 0 < (p^2+q^2)^2 := by
  apply sq_pos_of_pos
  rcases h with h|h <;> nlinarith [sq_pos_of_ne_zero h]
theorem filteredAverage (p q : ℝ) (h : p≠0 ∨ q≠0) :
    0 < (p^4-2*p^2*q^2+2*q^4)^2 := by
  apply sq_pos_of_pos
  have e : p^4-2*p^2*q^2+2*q^4=(p^2-q^2)^2+(q^2)^2 := by ring
  rw [e]
  by_cases z : q=0
  · have hp := h.resolve_right (not_not.mpr z)
    rw [z]
    simp
    positivity
  · have hq := sq_pos_of_ne_zero (pow_ne_zero 2 z)
    nlinarith [sq_nonneg (p^2-q^2)]
theorem clock (r t : ℝ) : (2*r)*(t/2) = r*t := by ring
theorem splitEdge (n a : ℝ) : (2*n)*(a/2)=n*a := by ring
#print axioms top
#print axioms fourClasses
#print axioms window
#print axioms balanced
#print axioms nullOverlap
#print axioms schwarz
#print axioms stableFailure
#print axioms signature
#print axioms staticControl
#print axioms controlPSD
#print axioms sumPSD
#print axioms signPair
#print axioms blindLink
#print axioms oddLink
#print axioms compensate
#print axioms evenAverage
#print axioms filteredAverage
#print axioms clock
#print axioms splitEdge
end Transfer
