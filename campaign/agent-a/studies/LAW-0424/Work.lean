import Mathlib
namespace L424

theorem seventh (g : ℂ) :
    (17+36*g-6*g^2)/216 - (11+48*g-12*g^2)/216 = (g-1)^2/36 := by ring

-- Two-state Schur complement. u and v are the two hidden loop responses.
theorem twoVisits (a b c u v : ℂ) :
    (a-b*u*c) - (a-b*v*c) = b*(v-u)*c := by ring

theorem cancelFirst (a u v h : ℂ) :
    (a+h*u*h) - (a+h*v*h) = h^2*(u-v) := by ring

theorem doubleControl (x y : ℂ) :
    ((x+y)/2)^2 - ((x-y)/2)^2 = x*y := by ring

-- Resolvent identity with noncommuting matrices, supplied inverse identities.
theorem feedback {R : Type*} [Ring R] (p q c l r : R)
    (hl : l*(1-p*c)=1) (hr : (1-c*q)*r=1) :
    l*p - q*r = l*(p-q)*r := by
  calc
    _ = l*p*((1-c*q)*r) - (l*(1-p*c))*q*r := by rw [hl,hr,mul_one,one_mul]
    _ = _ := by noncomm_ring

-- Consequence of flux conservation and a uniform bound on the inner map.
theorem flux (f y z q : ℝ) (h : f^2+y^2=1+z^2) (hz : z^2 ≤ q^2*f^2) :
    (1-q^2)*f^2 ≤ 1 := by nlinarith [sq_nonneg y]

theorem gain (s f g : ℝ) (hs : 0 ≤ s) (hf : s*f^2 ≤ 1) (hg : s*g^2 ≤ 1) :
    s*(f*g) ≤ 1 := by
  nlinarith [mul_nonneg hs (sq_nonneg (f-g))]

theorem transfer (s d e f g : ℝ) (hs : 0 ≤ s) (hd : 0 ≤ d)
    (hf : s*f^2 ≤ 1) (hg : s*g^2 ≤ 1) (he : e ≤ d*(f*g)) : s*e ≤ d := by
  nlinarith [mul_le_mul_of_nonneg_left he hs,
    mul_le_mul_of_nonneg_left (gain s f g hs hf hg) hd]

theorem robust {X : Type*} [MetricSpace X] (a b y : X) (r : ℝ)
    (hd : 2*r < dist a b) (hy : dist a y ≤ r) : dist y a < dist y b := by
  rw [dist_comm y a]
  linarith [dist_triangle a y b]

theorem overlap (a b : ℝ) : (a+b)/2-a = b-(a+b)/2 := by ring

theorem llr (a b y : ℝ) :
    (y-a)^2 - (y-b)^2 = 2*(b-a)*(y-(a+b)/2) := by ring

theorem noOrigin (x : ℝ) (h : x ≠ 0) : x/x=1 := div_self h

#print axioms seventh
#print axioms twoVisits
#print axioms cancelFirst
#print axioms doubleControl
#print axioms feedback
#print axioms flux
#print axioms gain
#print axioms transfer
#print axioms robust
#print axioms overlap
#print axioms llr
#print axioms noOrigin
end L424
