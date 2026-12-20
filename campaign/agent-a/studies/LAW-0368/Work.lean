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
  ring

theorem supported (energy pressure wall : ℝ) (h : pressure + wall = 0) :
    energy + pressure + wall = energy := by linarith

theorem overlap (x : ℝ) :
    (1-x)^3*(1+x) = 1-2*x+2*x^3-x^4 := by ring

theorem densityRival (n t r : ℝ) (hr : r ≠ 0) :
    (n/r^4)*(r*t)^4 = n*t^4 := by
  field_simp
  ring
structure Pole where
  A : ℝ
  B : ℝ
  C : ℝ
  D : ℝ
  E : ℝ
  w : ℝ
  slow : w ≤ 1
  speed : 0 < w
  tensor : 0 ≤ E
  vector : 0 ≤ D+2*w*E
  tt : C+E/2 = 0
  atMix : B+C*w = 0
  aa : A+(2*B+D)*w+(C+E)*w^2 = 0

theorem speedIdentity (p : Pole) :
    p.B-p.A = (1-p.w)*p.B + p.w*(p.D+2*p.w*p.E) := by
  linear_combination -p.aa + 3*p.w*p.atMix - 2*p.w^2*p.tt

theorem bPositive (p : Pole) : 0 ≤ p.B := by
  have hb : p.B = p.w*p.E/2 := by
    linear_combination p.atMix - p.w*p.tt
  rw [hb]
  exact div_nonneg (mul_nonneg p.speed.le p.tensor) (by norm_num)

theorem diffPositive (p : Pole) : 0 ≤ p.B-p.A := by
  rw [speedIdentity]
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr p.slow) (bPositive p))
    (mul_nonneg p.speed.le p.vector)

theorem rigidity (p : Pole) (heq : p.B-p.A = 0) :
    p.A=p.B ∧ p.C= -p.B ∧ p.D= -4*p.B ∧ p.E=2*p.B ∧ (p.w=1 ∨ p.B=0) := by
  have h1 := mul_nonneg (sub_nonneg.mpr p.slow) (bPositive p)
  have h2 := mul_nonneg p.speed.le p.vector
  have hz := speedIdentity p
  have hv : p.D+2*p.w*p.E = 0 := by
    apply (mul_eq_zero.mp (show p.w*(p.D+2*p.w*p.E) = 0 by linarith)).resolve_left
    exact ne_of_gt p.speed
  have hw : (1-p.w)*p.B = 0 := by linarith
  have hb : p.B = p.w*p.E/2 := by
    linear_combination p.atMix - p.w*p.tt
  rcases mul_eq_zero.mp hw with h | h
  · have hu : p.w=1 := by linarith
    rw [hu] at hv hb
    exact ⟨by linarith, by linarith [p.tt], by linarith, by linarith, Or.inl hu⟩
  · have he : p.E=0 := by
      exact (mul_eq_zero.mp (show p.w*p.E=0 by linarith)).resolve_left (ne_of_gt p.speed)
    rw [he] at hv
    exact ⟨by linarith, by linarith [p.tt], by linarith, by linarith, Or.inr h⟩

theorem finitePoles {ι : Type} (s : Finset ι) (p : ι → Pole)
    (a : (∑ i ∈ s, (p i).A) = 1/2) (b : (∑ i ∈ s, (p i).B) = 1/2)
    (i : ι) (hi : i ∈ s) :
    (p i).A=(p i).B ∧ (p i).C= -(p i).B ∧ (p i).D= -4*(p i).B ∧
    (p i).E=2*(p i).B ∧ ((p i).w=1 ∨ (p i).B=0) := by
  apply rigidity
  have h : (∑ j ∈ s, ((p j).B-(p j).A)) = 0 := by
    rw [Finset.sum_sub_distrib, b, a, sub_self]
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => diffPositive (p j))).mp h i hi
-- First variations. Inputs are the two integrated responses in the exterior.
def tilt (g m p : ℝ) := ((1-g)*m+(1+g)*p)/2
def radar (g : ℝ) := (1+g)*Real.log 2 - 1
def segment (r v : ℝ) := Real.log ((r+v)/(r-v))/v
def lapse (r v : ℝ) := -(1+v^2)/(1-v^2)*segment r v/2
def fixedCone (r v : ℝ) :=
  -3/4*((1-r^2/v^2)*segment r v+2*r/v^2)
theorem moments (r v i j k : ℝ) (hv : v ≠ 0)
    (a : r*i+v*j=2) (b : r*j+v*k=0) :
    i-k=(1-r^2/v^2)*i+2*r/v^2 := by
  field_simp

  nlinarith [congrArg (fun x => r*x) a, congrArg (fun x => v*x) b]

theorem lineGR (r v : ℝ) (h : 1-v^2 ≠ 0) (hv : v ≠ 0) :
    lapse r v = -((1+v^2)*Real.log ((r+v)/(r-v)))/(2*v*(1-v^2)) := by
  unfold lapse segment
  field_simp
  ring

theorem lineFixed (r v j k : ℝ) (hv : v ≠ 0)
    (a : r*segment r v + v*j = 2) (b : r*j + v*k = 0) :
    -3/4*(segment r v - k) = fixedCone r v := by
  rw [moments r v _ j k hv a b]
  rfl

theorem tiltAffine (g m p : ℝ) :
    tilt g m p = (m+p)/2 + g*((p-m)/2) := by unfold tilt; ring
theorem tiltRead (g m p : ℝ) (h : p ≠ m) :
    (2*tilt g m p-m-p)/(p-m)=g := by
  apply (div_eq_iff (sub_ne_zero.mpr h)).2
  unfold tilt
  ring
theorem staticBlind (g m : ℝ) : tilt g m m = m := by unfold tilt; ring
theorem radarAffine (g : ℝ) :
    radar g = (Real.log 2 - 1)+g*Real.log 2 := by unfold radar; ring
theorem radarRead (g : ℝ) :
    (radar g + 1)/Real.log 2 - 1 = g := by
  have h : Real.log 2 ≠ 0 := ne_of_gt (Real.log_pos (by norm_num))
  unfold radar
  rw [sub_add_cancel, mul_div_cancel_right₀ _ h]
  ring

theorem noReachOnThinning {α : Type} (R : α → α → Prop) (keep : α → Prop)
    (x y : Subtype keep) :
    (fun i j : Subtype keep => R i.val j.val) x y ↔ R x.val y.val := Iff.rfl
def angular (a b c d e x : ℝ) := a+2*b+c+d*x+e*x^2

theorem twoAngles (a b : ℝ) :
    (angular a b c d e (-1)+2*angular a b c d e (1/2))/3 - a - 2*b = c+e/2 := by
  unfold angular
  ring

theorem experiment (a b : ℝ) :
    (angular a b c d e 1 + 2*angular a b c d e (-1/2))/3 - a - 2*b = c+e/2 := by
  unfold angular
  ring

def Pole.beam0 (p : Pole) := angular p.A p.B p.C p.D p.E 1

theorem opticalBudget (p : Pole) :
    p.beam0 + (p.B-p.A) = (p.E-2*p.B)/2+(p.D+2*p.w*p.E) := by
  unfold Pole.beam0 angular
  linear_combination 4*p.atMix + (1-4*p.w)*p.tt

theorem opticalIdentity (p : Pole) :
    p.w*p.beam0 = (1-p.w)*(p.B-p.A) := by
  unfold Pole.beam0 angular
  linear_combination p.aa + (p.w-1)*p.atMix + (2*p.w-2*p.w^2)*p.tt

theorem opticalPositive (p : Pole) : 0 ≤ p.beam0 := by
  by_contra! hn
  have he := mul_neg_of_pos_of_neg p.speed hn
  rw [opticalIdentity] at he
  exact (not_lt_of_ge (mul_nonneg (sub_nonneg.mpr p.slow) (diffPositive p))) he

theorem shearBudget (p : Pole) :
    0 ≤ p.E-2*p.B ∧ p.E-2*p.B ≤ 2*(p.beam0 + (p.B-p.A)) := by
  have hb : p.B = p.w*p.E/2 := by
    linear_combination p.atMix - p.w*p.tt
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr p.slow) p.tensor]
  · linarith [opticalBudget p,p.vector]
-- No assumption of silent spherical sources in this section.
structure Mode where
  A : ℝ
  B : ℝ
  C : ℝ
  D : ℝ
  E : ℝ
  w : ℝ
  slow : w ≤ 1
  speed : 0 < w
  tensor : 0 ≤ E
  vector : 0 ≤ D+2*w*E
  positive : ∀ a s : ℝ, 0 ≤
    (A+w^2*E/2*(-1)+w*(D+2*w*E))*a^2+2*(B-w*E/2)*a*s+(C+E/2)*s^2

def Mode.g (p : Mode) := angular p.A p.B p.C p.D p.E 1
def Mode.m (p : Mode) := p.C+p.E/2
def Mode.h (p : Mode) := p.B-p.w*p.E/2+p.m
def Mode.loss (p : Mode) := (1-p.w)*p.E/2+(p.D+2*p.w*p.E)

theorem lossPositive (p : Mode) : 0 ≤ p.loss :=
  add_nonneg (div_nonneg (mul_nonneg (sub_nonneg.mpr p.slow) p.tensor) (by norm_num)) p.vector

theorem shiftedPSD (p : Mode) (x y : ℝ) :
    0 ≤ p.g*x^2+2*p.h*x*y+p.m*y^2 := by
  have ha := p.positive x (x+y)
  have hb := mul_nonneg (mul_nonneg (sub_nonneg.mpr p.slow) (lossPositive p)) (sq_nonneg x)
  unfold Mode.loss at hb
  unfold Mode.g angular Mode.h Mode.m
  linarith

theorem lossEq (p : Mode) :
    p.loss = p.g+(p.B-p.A)+2*p.m-3*p.h := by
  unfold Mode.loss Mode.g angular Mode.h Mode.m
  ring

theorem robust {ι : Type} (s : Finset ι) (p : ι → Mode) :
    ((∑ i ∈ s, (p i).g) + (∑ i ∈ s, ((p i).B-(p i).A)) +
     2*(∑ i ∈ s, (p i).m) - (∑ i ∈ s, (p i).loss))^2 ≤
     9*(∑ i ∈ s, (p i).g)*(∑ i ∈ s, (p i).m) := by
  have sumEq : (∑ i ∈ s, (p i).loss) =
      (∑ i ∈ s, (p i).g)+(∑ i ∈ s, ((p i).B-(p i).A))+
      2*(∑ i ∈ s, (p i).m)-3*(∑ i ∈ s, (p i).h) := by
    simp only [lossEq, Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.mul_sum]
  have ps : ∀ a b : ℝ, 0 ≤ (∑ i ∈ s, (p i).g)*a^2+
      2*(∑ i ∈ s, (p i).h)*a*b+(∑ i ∈ s, (p i).m)*b^2 := by
    intro a b
    simp only [Finset.mul_sum, Finset.sum_mul, ← Finset.sum_add_distrib]
    exact Finset.sum_nonneg (fun i _ => shiftedPSD (p i) a b)
  have h := determinant (∑ i ∈ s, (p i).g) (∑ i ∈ s, (p i).h) (∑ i ∈ s, (p i).m)
    (by simpa using ps 1 0) (by simpa using ps 0 1) ps
  rw [sumEq]
  nlinarith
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
#print axioms W368.speedIdentity
#print axioms W368.bPositive
#print axioms W368.diffPositive
#print axioms W368.rigidity
#print axioms W368.finitePoles
#print axioms W368.moments
#print axioms W368.lineGR
#print axioms W368.lineFixed
#print axioms W368.tiltAffine
#print axioms W368.tiltRead
#print axioms W368.staticBlind
#print axioms W368.radarAffine
#print axioms W368.radarRead
#print axioms W368.noReachOnThinning
#print axioms W368.twoAngles
#print axioms W368.experiment
#print axioms W368.opticalBudget
#print axioms W368.opticalIdentity
#print axioms W368.opticalPositive
#print axioms W368.shearBudget
#print axioms W368.lossPositive
#print axioms W368.shiftedPSD
#print axioms W368.lossEq
#print axioms W368.robust
