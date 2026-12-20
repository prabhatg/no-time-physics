import Mathlib
open Finset
noncomputable section
namespace E360
variable {ι : Type} [Fintype ι]

def avg (p h : ι → ℝ) : ℝ := ∑ i, p i * h i
def pur (p : ι → ℝ) : ℝ := ∑ i, (p i)^2
def kept (p : ι → ℝ) (i : ι) := p i * (1-p i)

theorem available (p : ι → ℝ) (hp : ∑ i, p i = 1) :
    ∑ i, kept p i = 1 - pur p := by
  unfold kept pur
  simp_rw [mul_sub, mul_one, ← sq]
  rw [sum_sub_distrib, hp]

theorem support (p : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (hq : ∀ i, p i ≤ 1) (hn : ∑ i, p i = 1) : pur p ≤ 1 := by
  have h : 0 ≤ ∑ i, kept p i :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hp i) (sub_nonneg.mpr (hq i))
  rw [available p hn] at h
  linarith

theorem stressSum (p h : ι → ℝ) :
    avg (kept p) h = avg p h - avg (fun i => p i ^ 2) h := by
  unfold avg kept
  rw [← sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem exchangeLoss (p h : ι → ℝ) (hP : pur p < 1) :
    avg p h - avg (kept p) h / (1-pur p) =
    (avg (fun i => p i ^ 2) h - pur p * avg p h) / (1-pur p) := by
  rw [stressSum]
  have h1 : 1-pur p ≠ 0 := by linarith
  field_simp
  ring

theorem reverseSign (s t k : ℝ) 
    (hk' : k < 1) (ht : s < t) : (s-t)/(1-k) < 0 :=
  div_neg_of_neg_of_pos (sub_neg.mpr ht) (by linarith)

theorem finiteColor (p h : ι → ℝ) (d : ℝ) :
    avg (fun i => p i * (d - p i)) h =
    d * avg p h - avg (fun i => p i ^ 2) h := by
  unfold avg
  rw [Finset.mul_sum, ← sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem exclusion (a b c d : ℝ) :
    (a*d-b*c)^2 = (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2 := by ring

theorem odds (w g k : ℝ) (h : w ≠ 0) :
    (k*w-g)/w = k-g/w := by
  field_simp

theorem rankWitness (f r c d M R C : ℝ) (h1 : f = 16*M)
    (h2 : r = 12*R) (h3 : c = 12*C) (h4 : 2*d ≤ f)
    (h5 : f ≤ r+c+d) : M ≤ 3/2*(R+C) := by linarith

theorem rankNoise (m r c e M R C : ℝ)
    (a : m ≤ 3/2*(r+c)) (b : M ≤ m+e) (d : r ≤ R+e) (f : c ≤ C+e) :
    M - 3/2*(R+C) ≤ 4*e := by linarith

theorem thirdOrder (a b c : ℝ) :
    (a+b+c)^3 - 3*(a+b+c)*(a^2+b^2+c^2) + 2*(a^3+b^3+c^3) =
    6*a*b*c := by ring

theorem rowNorm (p : ι → ℝ) (h : ∑ i, p i = 1) (i : ι) :
    1 - 2*p i + 3 * ∑ j, p j = 4-2*p i := by rw [h]; ring

theorem squareWeights (a b r : ℝ) (hr : 0 ≤ r)
    (h1 : r ≤ a) (h2 : a ≤ 1) (k1 : r ≤ b) (k2 : b ≤ 1) :
    r^2 ≤ ((a+b)/2)^2 ∧ ((a+b)/2)^2 ≤ 1 := by
  have x : r ≤ (a+b)/2 := by linarith
  have y : (a+b)/2 ≤ 1 := by linarith
  have z : 0 ≤ (a+b)/2 := by linarith
  constructor
  · exact pow_le_pow_left₀ hr x 2
  · nlinarith [mul_nonneg z (sub_nonneg.mpr y)]

theorem weighted (p t : ι → ℝ) (a b : ℝ)
    (h : ∀ i, 0 ≤ p i) (h1 : ∀ i, a ≤ t i) (h2 : ∀ i, t i ≤ b) :
    a * (∑ i, p i) ≤ avg p t ∧ avg p t ≤ b * (∑ i, p i) := by
  unfold avg
  rw [Finset.mul_sum, Finset.mul_sum]
  constructor
  · apply Finset.sum_le_sum
    intro i _
    rw [mul_comm a]
    exact mul_le_mul_of_nonneg_left (h1 i) (h i)
  · apply Finset.sum_le_sum
    intro i _
    rw [mul_comm b]
    exact mul_le_mul_of_nonneg_left (h2 i) (h i)

theorem echo (m e x : ℝ) (hx : 0 ≤ x) (h : m*e = x^2) :
    Real.sqrt (m*e) = x := by rw [h, Real.sqrt_sq hx]

theorem traceReturns (x y z : ℝ) :
    (x+y)+(y+z)-(x+z)=2*y := by ring

theorem stressDisk (x y : ℝ) :
    (x^2-y^2)^2+(2*x*y)^2=(x^2+y^2)^2 := by ring

theorem recoil (x y a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a+b)*(x^2/a+y^2/b)-(x+y)^2=(b*x-a*y)^2/(a*b) := by
  field_simp
  ring

theorem work (p a b : ℝ) :
    p*(a+b)-p*a=p*b := by ring

theorem poleMatch (p a : ℝ) :
    (p+a)^2-4*p*a=(p-a)^2 := by ring

theorem slip (p k : ℝ) (h : k ≠ 0) :
    k*(p+1/k)-k*p=1 := by
  field_simp
  ring

theorem thermalVacuum (a b c z : ℝ) :
    (1+z*a)*(1+z*b)*(1+z*c)=1+(a+b+c)*z+(a*b+b*c+c*a)*z^2+a*b*c*z^3 := by ring

theorem leakage (x y z a b c : ℝ) :
    (x+y+a)+(y+z+c)-(x+z+b)-2*y=a+c-b := by ring

theorem fourth (x y z u v w t : ℝ) :
    (x+t)+(y-t)+u=x+y+u ∧ (x+t)+z+(v-t)=x+z+v ∧
    (y-t)+z+(w+t)=y+z+w ∧ u+(v-t)+(w+t)=u+v+w := by
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem ledger : 3+2+9+4+1+1+1+1 = (22 : ℕ) := by decide

theorem jumpDisk (r a b : ℝ) (h : a^2+b^2 ≤ 1) :
    (r*(1-a))^2+(r*b)^2 ≤ 2*r*(r*(1-a)) := by
  nlinarith [mul_le_mul_of_nonneg_left h (sq_nonneg r)]

theorem jumpFloor (g w r : ℝ) (hg : 0 < g)
    (h : g^2+w^2 ≤ 2*r*g) : w^2/(2*g) ≤ r := by
  apply (div_le_iff₀ (by positivity : 0 < 2*g)).mpr
  nlinarith [sq_nonneg g]

theorem pairFloor (g h w r : ℝ)
    (a : w^2 ≤ 2*r*g) (b : w^2 ≤ 2*r*h) (k : 0 < g+h) :
    w^2/(g+h) ≤ r := by
  apply (div_le_iff₀ k).mpr
  nlinarith

theorem diamondSplit (t v : ℝ) (k : v ≠ 0) :
    2 * ((t/2)^2/(v/16)) = 8 * (t^2/v) := by
  field_simp
  ring

theorem crossGram (x y r : ℝ)
    (h : r^2 ≤ x*y) : 0 ≤ x*y-r^2 :=
  sub_nonneg.mpr h

theorem chargeMass (a b x y : ℝ) :
    (a-b)^2+(x-y)^2=(a^2+x^2)+(b^2+y^2)-2*(a*b+x*y) := by ring

end E360
#print axioms E360.available
#print axioms E360.support
#print axioms E360.stressSum
#print axioms E360.exchangeLoss
#print axioms E360.reverseSign
#print axioms E360.finiteColor
#print axioms E360.exclusion
#print axioms E360.odds
#print axioms E360.rankWitness
#print axioms E360.rankNoise
#print axioms E360.thirdOrder
#print axioms E360.rowNorm
#print axioms E360.squareWeights
#print axioms E360.weighted
#print axioms E360.echo
#print axioms E360.traceReturns
#print axioms E360.stressDisk
#print axioms E360.recoil
#print axioms E360.work
#print axioms E360.poleMatch
#print axioms E360.slip
#print axioms E360.thermalVacuum
#print axioms E360.leakage
#print axioms E360.fourth
#print axioms E360.ledger
#print axioms E360.jumpDisk
#print axioms E360.jumpFloor
#print axioms E360.pairFloor
#print axioms E360.diamondSplit
#print axioms E360.crossGram
#print axioms E360.chargeMass
