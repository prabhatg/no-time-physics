import Mathlib
noncomputable section
namespace W368

-- Energy, spatial trace, squared current and squared spatial stress.
def response (c d e a s j u : ℝ) :=
  a^2/2 + a*s + c*s^2 + d*j + e*u

def radial (c d e a t : ℝ) :=
  response c d e a (a+t) (a^2) (a^2+t^2/2)
def first (c d e : ℝ) := radial c d e 1 2
def second (c d e : ℝ) := radial c d e 0 1
def cross (c e : ℝ) := 1/2 + 3*c + e
def sumDrive (c d e : ℝ) := radial c d e 1 3

variable (c d e : ℝ)
theorem nullSplit (a t w h : ℝ) :
    response c d e a (a+t) (a^2+w) (a^2+t^2/2+2*w+h) =
    radial c d e a t + (d+2*e)*w + e*h := by
  unfold radial response
  ring

theorem basisExpansion (x y : ℝ) :
    radial c d e x (2*x+y) =
    first c d e*x^2 + 2*cross c e*x*y + second c d e*y^2 := by
  unfold first second cross radial response
  ring

theorem driveSum :
    sumDrive c d e = first c d e + 2*cross c e + second c d e := by
  unfold sumDrive first second cross radial response
  ring

theorem current :
    d+2 = first c d e - 3*cross c e := by
  unfold first cross radial response
  ring

theorem shear :
    e-1 = -2*cross c e + 6*second c d e := by
  unfold second cross radial response
  ring

theorem traceCoeff :
    c+1/2 = cross c e - 2*second c d e := by
  unfold second cross radial response
  ring

theorem reconstruct :
    2*(d+2) = 5*first c d e + 3*second c d e - 3*sumDrive c d e := by
  linarith [current c d e, driveSum c d e]

theorem twoQuiet (hx : first c d e = 0) (hy : second c d e = 0)
    (pos : ∀ a t, 0 ≤ radial c d e a t) :
    c = -1/2 ∧ d = -2 ∧ e = 1 := by
  have hp : 0 ≤ radial c d e 1 (2*1+1) := pos _ _
  have hm : 0 ≤ radial c d e 1 (2*1+(-1)) := pos _ _
  rw [basisExpansion, hx, hy] at hp hm
  have hk : cross c e = 0 := by linarith
  exact ⟨by linarith [traceCoeff c d e], by linarith [current c d e],
    by linarith [shear c d e]⟩

theorem determinant (x h y : ℝ) (hx : 0 ≤ x) (_hy : 0 ≤ y)
    (pos : ∀ a b : ℝ, 0 ≤ x*a^2+2*h*a*b+y*b^2) :
    h^2 ≤ x*y := by
  by_cases hh : x = 0
  · have hh0 : h = 0 := by
      by_contra hn
      have hp := pos (-(y+1)/(2*h)) 1
      rw [hh] at hp
      have he : 2*h*(-(y+1)/(2*h)) = -(y+1) := by field_simp
      rw [he] at hp
      linarith
    simp [hh,hh0]
  · have hp := pos (-h) x
    apply le_of_mul_le_mul_left _ (lt_of_le_of_ne hx (Ne.symm hh))
    nlinarith

theorem powerBound (pos : ∀ a t, 0 ≤ radial c d e a t) :
    (d+2-first c d e)^2 ≤ 9*first c d e*second c d e := by
  have h := determinant (first c d e) (cross c e) (second c d e)
    (pos 1 2) (pos 0 1) (by
      intro a b
      rw [← basisExpansion]
      exact pos _ _)
  rw [current]
  nlinarith

theorem scalarRadiates (a t : ℝ) :
    radial (1/2) 0 0 a t = (2*a+t)^2/2 := by
  unfold radial response
  ring

theorem tensorSilent (a t : ℝ) :
    radial (-1/2) (-2) 1 a t = 0 := by
  unfold radial response
  ring

theorem tensorPositive (a t w h : ℝ) :
    response (-1/2) (-2) 1 a (a+t) (a^2+w) (a^2+t^2/2+2*w+h) = h := by
  rw [nullSplit, tensorSilent]
  ring

theorem einsteinContraction (a s j u : ℝ) :
    response (-1/2) (-2) 1 a s j u = a^2-2*j+u-(-a+s)^2/2 := by
  unfold response
  ring

theorem frameBlind (a s j u : ℝ) :
    response (1/2) 0 0 a s j u = (a+s)^2/2 := by
  unfold response
  ring

theorem passiveObstruction (p m k err : ℝ) (pos : 0 ≤ p+m-2*k)
    (hp : p ≤ err) (hm : m ≤ err) (hk : 4-k ≤ err) : 2 ≤ err := by
  linarith

theorem residueBound (p m k err cutoff : ℝ) (pos : -2*cutoff ≤ p+m-2*k)
    (hp : p ≤ err) (hm : m ≤ err) (hk : 4-k ≤ err) : 2-cutoff/2 ≤ err := by
  linarith

theorem gram {ι : Type} (s : Finset ι) (p m w : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    0 ≤ (∑ i ∈ s, w i*(p i)^2) + (∑ i ∈ s, w i*(m i)^2) -
      2*(∑ i ∈ s, w i*p i*m i) := by
  rw [← Finset.sum_add_distrib, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_nonneg
  intro i hi
  have hp := mul_nonneg (hw i hi) (sq_nonneg (p i-m i))
  linarith

theorem beam (x : ℝ) (hx : -1 ≤ x) (hx' : x ≤ 1) :
    |2-(1-x)^2| ≤ 2 := by
  rw [abs_le]
  constructor <;> nlinarith [sq_nonneg (1-x)]

theorem reachChange (tau base delay : ℝ)
    (h : base ≤ tau) (hh : tau < base + delay) :
    base ≤ tau ∧ ¬ base + delay ≤ tau := ⟨h, not_le.mpr hh⟩

theorem redshift (u m p : ℝ) (hu : u ≠ 0) :
    u^2*m^2 + u^4*(p/u)^2 = u^2*(m^2+p^2) := by
  field_simp
  <;> ring

theorem supported (energy pressure wall : ℝ) (h : pressure + wall = 0) :
    energy + pressure + wall = energy := by linarith

theorem overlap (x : ℝ) :
    (1-x)^3*(1+x) = 1-2*x+2*x^3-x^4 := by ring

theorem densityRival (n t r : ℝ) (hr : r ≠ 0) :
    (n/r^4)*(r*t)^4 = n*t^4 := by
  field_simp
  <;> ring
end W368
#print axioms W368.nullSplit
#print axioms W368.basisExpansion
#print axioms W368.driveSum
#print axioms W368.current
#print axioms W368.shear
#print axioms W368.traceCoeff
#print axioms W368.reconstruct
#print axioms W368.twoQuiet
#print axioms W368.determinant
#print axioms W368.powerBound
#print axioms W368.scalarRadiates
#print axioms W368.tensorSilent
#print axioms W368.tensorPositive
#print axioms W368.einsteinContraction
#print axioms W368.frameBlind
#print axioms W368.passiveObstruction
#print axioms W368.residueBound
#print axioms W368.gram
#print axioms W368.beam
#print axioms W368.reachChange
#print axioms W368.redshift
#print axioms W368.supported
#print axioms W368.overlap
#print axioms W368.densityRival
