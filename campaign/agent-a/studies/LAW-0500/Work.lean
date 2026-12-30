import Mathlib
namespace L500
open Finset
variable (a b c d e f g h i j k l m n p q r s t u v w x y z : ℝ)

-- Geometric amplitude and its finite bank.
theorem vertex (hs : r^2+s^2=1) :
    (r*x+s*y)^2+(s*x-r*y)^2=x^2+y^2 := by
  linear_combination (x^2+y^2)*hs
theorem tail (N : ℕ) :
    (∑ j ∈ range N, (1-q)*q^j) + q^N=1 := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,pow_succ]; linarith
theorem coherent (z : ℂ) (N : ℕ) :
    (1-z)*(∑ j ∈ range N,z^j) = 1-z^N := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, pow_succ]
    linear_combination ih
theorem equalCharge (m j : ℕ) (h : j ≤ m) : j+(m-j)=m := by omega
theorem commonEnergy : j*x+(m-j)*x=m*x := by ring
theorem noGlobalChange (h : a=b) : a*x-b*x=0 := by rw [h];ring

-- Unit disk normalization
theorem kernel (a b c d : ℝ) :
    (1-a*c-b*d)^2+(a*d-b*c)^2 =
    (1-a^2-b^2)*(1-c^2-d^2)+(a-c)^2+(b-d)^2 := by ring
theorem mobius (a b c : ℂ) :
    (1-star a*b)*(1-a*star c)-(b-a)*(star c-star a) =
    (1-a*star a)*(1-b*star c) := by ring
theorem anchor (a b : ℝ) (z : ℂ) :
    (1-z)*(a:ℂ)*(b:ℂ) = (a:ℂ)*(b:ℂ)-z*(a:ℂ)*(b:ℂ) := by ring
theorem cyclePhase (x y z u v w : ℂ) (hu : star u*u=1)
    (hv : star v*v=1) (hw : star w*w=1) :
    (star u*x*v)*(star v*y*w)*(star w*z*u)=x*y*z := by
  calc
    _ = (star u*u)*(star v*v)*(star w*w)*(x*y*z) := by ring
    _ = _ := by rw [hu,hv,hw]; ring
theorem phaseNorm (x y a b : ℝ) :
    (x*a-y*b)^2+(x*b+y*a)^2=(x^2+y^2)*(a^2+b^2) := by ring
-- A = squared overlap with the anchor on the first side, C on the other.
theorem triad (ha : 0<a) (hc : 0<c)
    (hn : x^2+y^2=a*b*c)
    (hk : (x-a*c)^2+y^2=(1-a)*(1-c)*(x^2+y^2)) :
    2*x=a*b+b*c+c*a-a*b*c := by
  apply mul_left_cancel₀ (show a*c ≠ 0 by positivity)
  linear_combination -hk + (a+c-a*c)*hn
theorem determinant (ht : 2*x=a*b+b*c+c*a-a*b*c) :
    1-a-b-c+2*x=(1-a)*(1-b)*(1-c) := by linarith
theorem signOnly (h1 : x^2+y^2=a*b*c) (h2 : x^2+v^2=a*b*c) :
    y=v ∨ y= -v := by
  have m : (y-v)*(y+v)=0 := by linarith
  rcases mul_eq_zero.mp m with m|m
  · exact Or.inl (by linarith)
  · exact Or.inr (by linarith)
theorem polePair (h : (1+x^2)*a=1) (hx : 0<a) : 1/a-1=x^2 := by
  field_simp
  linarith
theorem poleCycle (h : x+y+z=0) :
    2*(1-x*y-y*z-z*x)=2+x^2+y^2+z^2 := by
  linear_combination -(x+y+z)*h
theorem threeCounts : (2-(1:ℝ)/4-1/4-1/4+2*(3/16-1/64))/9=17/96 := by norm_num
theorem witness (hx : x^2+y^2=1) :
    (a+b*x)^2+(b*y)^2=a^2+b^2+2*a*b*x := by linear_combination b^2*hx
theorem independentZero : (1:ℝ)-3*(1/2)^2+2*(1/2)^3=1/2 := by norm_num

-- Beyond three stations: consistency of the entire anchored matrix
theorem rankOne (a b c : ℂ) :
    (star a*b)*(star b*c)=(star b*b)*(star a*c) := by ring
theorem factor (a b c d : ℂ) (hd : d≠0)
    (h : a*b=d*c) : c=a*b/d := (eq_div_iff hd).mpr (by rw [h];ring)
theorem strictFour : (3:ℝ)*(1/4)<1 := by norm_num
theorem fourAngle :
    2*((1:ℝ)/4)^3*(47/128)=3*(1/16)^2-(1/16)^3 := by norm_num
theorem fourFailure (h : x=1-(1/4)*(47/128)) (hy : y≠0) :
    2*x*y ≠ (15/16)*y := by
  intro h1
  apply hy
  rw [h] at h1
  linarith

-- Affine maps between unsynchronized labels
theorem rate (ha : 0<a) (hb : 0<b) :
    (b/a)*(c/b)=c/a := by field_simp <;> ring
theorem incidence : (y-x)+(z-y)+(x-z)=0 := by ring
theorem twoWay : (a+y-x)+(b+x-y)=a+b := by ring
theorem threeWay : (a+y-x)+(b+z-y)+(c+x-z)=a+b+c := by ring
theorem reverseLoop :
    ((a+y-x)+(b+z-y)+(c+x-z))-((d+z-x)+(e+y-z)+(f+x-y))
      = (a-d)+(b-e)+(c-f) := by ring
theorem storeAlias : (d-h)+(t+h)=d+t := by ring
theorem pairOffset : a+y-x-((a+y-x)+(b+x-y))/2=y-x+(a-b)/2 := by ring
theorem potential (h1 : y-x≤a) (h2 : z-y≤b) : z-x≤a+b := by linarith
theorem circlePositive (h1 : y-x≤a) (h2 : z-y≤b) (h3 : x-z≤c) : 0≤a+b+c := by linarith
theorem metricTriangle (h1 : a≤b+c) (h2 : d≤e+f) :
    (a+d)/2≤(b+e)/2+(c+f)/2 := by linarith
theorem chronology (h1 : y-x≤a) (h2 : x-y≤b) :
    t-a≤t-(y-x) ∧ t-(y-x)≤t+b := by constructor <;> linarith

variable {ι : Type*}
def Feas (D : ι → ι → ℝ) (o : ι → ℝ) : Prop :=
    ∀ i j, o j-o i ≤ D i j
theorem attain (D : ι → ι → ℝ) (i : ι)
    (tri : ∀ a b c, D a c ≤ D a b+D b c) :
    Feas D (D i) := by
  intro a b
  linarith [tri i a b]
theorem forced (D : ι → ι → ℝ) (i j : ι)
    (tri : ∀ a b c, D a c ≤ D a b+D b c) (diag : ∀ a, D a a=0) :
    (∀ o, Feas D o → o j-o i<t) ↔ D i j<t := by
  constructor
  · intro h
    have m := h (D i) (attain D i tri)
    rw [diag] at m;linarith
  · intro h o ho
    exact lt_of_le_of_lt (ho i j) h
theorem allOffsets (D : ι → ι → ℝ) (i j : ι)
    (tri : ∀ a b c, D a c ≤ D a b+D b c) (diag : ∀ a, D a a=0)
    (hp : -D j i≤x) (hq : x≤D i j) :
    ∃ o, Feas D o ∧ o j-o i=x := by
  refine ⟨fun k => min (D i k) (x+D j k), ?_, ?_⟩
  · intro a b
    change min (D i b) (x+D j b) - min (D i a) (x+D j a) ≤ D a b
    apply sub_le_iff_le_add.mpr
    rcases le_total (D i a) (x+D j a) with h|h
    · rw [min_eq_left h]
      exact le_trans (min_le_left _ _) (by linarith [tri i a b])
    · rw [min_eq_right h]
      exact le_trans (min_le_right _ _) (by linarith [tri j a b])
  · simp only [diag,add_zero]
    rw [min_eq_right hq,min_eq_left (show 0≤x+D j i by linarith)]
    ring
theorem reciprocalUnique (h1 : a=b) (h2 : a+y-x=u) (h3 : b+x-y=v) :
    a=(u+v)/2 ∧ y-x=(u-v)/2 := by constructor <;> linarith
theorem lowerBound (h : x>0) (hr : 0<r) (hs : r≤x) : 1≤x/r := by
  apply (le_div_iff₀ hr).mpr;linarith
theorem feedbackCycle (ht : x+y+z=0) (hx : 0≤x) (hy : 0≤y) (hz : 0≤z) :
    x=0 ∧ y=0 ∧ z=0 := by constructor; linarith; constructor <;> linarith
-- Resonant conversions and side reservoirs
theorem resonant (ha : 0<a) (hb : 0<b) (hc : 0<c)
    (h1 : x*b=a) (h2 : y*c=b) (h3 : z*a=c) : x*y*z=1 := by
  apply mul_right_cancel₀ (show a*b*c ≠ 0 by positivity)
  calc
    _ = (x*b)*(y*c)*(z*a) := by ring
    _ = _ := by rw [h1,h2,h3]; ring
theorem workCycle (ha : 0<a) (hb : 0<b) (hc : 0<c)
    (h1 : x*b=a*(1+p)) (h2 : y*c=b*(1+q)) (h3 : z*a=c*(1+r)) :
    x*y*z=(1+p)*(1+q)*(1+r) := by
  apply mul_right_cancel₀ (show a*b*c ≠ 0 by positivity)
  calc
    _ = (x*b)*(y*c)*(z*a) := by ring
    _ = _ := by rw [h1,h2,h3]; ring
theorem leakBudget (ha : |a|≤k) (hb : |b|≤k) (hc : |c|≤k) :
    |a+b+c|≤3*k := by
  rw [abs_le] at *
  constructor <;> linarith
theorem wedge :
    a*(y-z)+b*(z-x)+c*(x-y)=(a-c)*(y-z)-(b-c)*(x-z) := by ring
theorem equalMass : a*(x-x)+b*(x-x)+c*(x-x)=0 := by ring
theorem indistinguishable : (a+x)-(b+x)=a-b := by ring
theorem velocityLoop (h : v ≠ 0) : (a/v+b/v+c/v)-(b/v+c/v+a/v)=0 := by ring
theorem twoGap (h : d=4*(1-x)) : 8*(1-x^2)=4*d-d^2/2 := by rw [h]; ring
theorem independentScores : (1:ℝ)-(4/5)^2 < (1/2)^2+(1/2)^2 := by norm_num
theorem equalRamp (ha : 0<a) (hs : a<1) : 0<(1-a)^2*(1+2*a) := by
  have : 0<1-a := by linarith
  positivity
theorem scaleAmbiguity (h : u ≠ 0) : (a/u)*(u*x)=a*x := by field_simp <;> ring
end L500
#print axioms L500.vertex
#print axioms L500.tail
#print axioms L500.coherent
#print axioms L500.equalCharge
#print axioms L500.commonEnergy
#print axioms L500.noGlobalChange
#print axioms L500.kernel
#print axioms L500.mobius
#print axioms L500.anchor
#print axioms L500.cyclePhase
#print axioms L500.phaseNorm
#print axioms L500.triad
#print axioms L500.determinant
#print axioms L500.signOnly
#print axioms L500.polePair
#print axioms L500.poleCycle
#print axioms L500.threeCounts
#print axioms L500.witness
#print axioms L500.independentZero
#print axioms L500.rankOne
#print axioms L500.factor
#print axioms L500.strictFour
#print axioms L500.fourAngle
#print axioms L500.fourFailure
#print axioms L500.rate
#print axioms L500.incidence
#print axioms L500.twoWay
#print axioms L500.threeWay
#print axioms L500.reverseLoop
#print axioms L500.storeAlias
#print axioms L500.pairOffset
#print axioms L500.potential
#print axioms L500.circlePositive
#print axioms L500.metricTriangle
#print axioms L500.chronology
#print axioms L500.attain
#print axioms L500.forced
#print axioms L500.allOffsets
#print axioms L500.reciprocalUnique
#print axioms L500.lowerBound
#print axioms L500.feedbackCycle
#print axioms L500.resonant
#print axioms L500.workCycle
#print axioms L500.leakBudget
#print axioms L500.wedge
#print axioms L500.equalMass
#print axioms L500.indistinguishable
#print axioms L500.velocityLoop
#print axioms L500.twoGap
#print axioms L500.independentScores
#print axioms L500.equalRamp
#print axioms L500.scaleAmbiguity
