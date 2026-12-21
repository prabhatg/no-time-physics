import Mathlib
noncomputable section
namespace L381

def R (a b c : ℝ) := a/2 - 3*b/2 + c

theorem projection (u v : ℝ) : R u (u+2*v) (u+3*v) = 0 := by
  unfold R
  ring

theorem commonRay (a b c u v : ℝ) :
    (b-a)*((u+c*v)-(u+a*v)) = (c-a)*((u+b*v)-(u+a*v)) := by ring

theorem positiveEven (t : ℝ) (h : 0 < t) : t + (-t) = 0 ∧ 0 < t+t := by
  constructor <;> linarith

theorem split (u v w : ℝ) : R u (u+2*v) (u+3*w) = 3*(w-v) := by
  unfold R
  ring

theorem projectedBeta (a b c y w g : ℝ) :
    R (199*a/50+27*b/10+44*c/5-17*y/10)
      (9*a/10+35*b/6+12*c-3*y/2+64*w*b/3)
      (11*a/10+9*b/2-26*c-2*y+48*g*c)
     = 87*a/50-29*b/10-198*c/5-3*y/5-32*w*b+48*g*c := by
  unfold R
  ring

theorem projectedOne (w g : ℝ) :
    R (41/10) (-19/6+4*w/3) (-7+2*g) = -1/5+2*(g-w) := by
  unfold R
  ring

theorem betaFloor (a b c y w g : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hw : w ≤ 1) (hg : 0 ≤ g) :
    -349*b/10-198*c/5-3*y/5 ≤
     87*a/50-29*b/10-198*c/5-3*y/5-32*w*b+48*g*c := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hw) hb, mul_nonneg hg hc]

theorem integrated (a b c d : ℝ) (h : a ≤ -0.40188)
    (hb : b ≤ 14.04) (hc : c ≤ 23.70) (hd : d ≤ 488) :
    a + 0.00008021*(34.9*b+39.6*c+0.6*d) < -0.263 := by linarith

theorem gap (a v w s : ℝ) (ha : a < -0.263) (hv : v ≤ 0.026)
    (hp : 0 ≤ v) (hw : w ≤ 10) (hs : 0 ≤ s)
    (he : s = a+v*w) : False := by
  nlinarith [mul_nonneg hp (sub_nonneg.mpr hw)]

theorem commonExcluded (base corr offset : ℝ)
    (h : base ≤ -0.4018) (hc : corr ≤ 0.265)
    (ho : offset ≤ 0.044) : base+corr+offset < 0 := by linarith

theorem pack (f u r : ℝ) (hf : 0 ≤ f) (hc : f ≤ 1) :
    0 ≤ (u-r)*(f - (if u < r then 1 else 0)) := by
  split
  · exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
  · exact mul_nonneg (by linarith) (by linarith)

theorem moment (a b r : ℝ) (h : 0 ≤ b-r*a+r^2/2) (hr : r = a) :
    a^2 ≤ 2*b := by subst r; linarith

theorem weighted (a b c x y z : ℝ)
    (hx : a^2 ≤ 2*x) (hy : b^2 ≤ 2*y) (hz : c^2 ≤ 2*z) :
    (45*a+3*b+8*c)^2 ≤ 112*(45*x+3*y+8*z) := by
  nlinarith [sq_nonneg (a-b), sq_nonneg (a-c), sq_nonneg (b-c)]

theorem vacuum (a b C p : ℝ) (h : a^2 ≤ 112*b)
    (hg : 2*p*C*a = 1) :
    3 ≤ 16*p^2*C*56*(3*C*b/2) := by
  calc
    (3 : ℝ) = 3*(2*p*C*a)^2 := by rw [hg]; norm_num
    _ ≤ _ := by nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (p*C))]

theorem clockLine (a s : ℝ) :
    3*a*(2*s/9) = 2*a*s/3 := by ring

theorem driftRival (u v a : ℝ) (ha : 0 < a) (hu : u ≠ v) :
    3*a*(2*v/9) ≠ 2*a*u/3 := by
  intro h
  apply hu
  apply mul_left_cancel₀ (ne_of_gt ha)
  linarith

theorem pairInverse (a b x y : ℝ) (h : a ≠ b) (e : a*x+y = b*x+y) :
    x = 0 := by
  have k : (a-b)*x = 0 := by linarith
  exact (mul_eq_zero.mp k).resolve_left (sub_ne_zero.mpr h)

theorem ratios (n d t : ℝ) (hd : 0 < d) (ht : 0 < t)
    (hlo : 0.996*t ≤ n) (hhi : n ≤ 1.004*t)
    (h1 : 0.996 ≤ d) (h2 : d ≤ 1.004) :
    0.99*t < n/d ∧ n/d < 1.01*t := by
  rw [lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor <;> nlinarith

theorem noScale (r t d k : ℝ) :
    r*(k*t) = (k*r)*t ∧ r*(2*(k*d)) = (k*r)*(2*d) := by
  constructor <;> ring

theorem echo (r d v : ℝ) (h : v ≠ 0) :
    r*(d + d/v) = 2*r*(d*(v+1)/(2*v)) := by field_simp; ring

theorem delay (r d s : ℝ) : r*(2*d+s) = r*(2*(d+s/2)) := by ring

theorem reversal (a b : ℝ) (h : a < b) : ¬ b < a := not_lt.mpr h.le

open Finset
variable {ι : Type} [Fintype ι]
def gram (L : ι → ι → ℝ) (i j : ι) := ∑ k, L k i * L k j
def tr (D : ι → ι → ℝ) := ∑ i, D i i
def prodMat (D E : ι → ι → ℝ) (i j : ι) := ∑ k, D i k * E k j

theorem first (L : ι → ι → ℝ) (h : ∀ i j, L i j = 0 ∨ L i j = 1) :
    tr (gram L) = ∑ i, ∑ k, L k i := by
  unfold tr gram
  refine sum_congr rfl fun i _ => sum_congr rfl fun k _ => ?_
  rcases h k i with e|e <;> simp [e]

theorem second (L : ι → ι → ℝ) :
    tr (prodMat (gram L) (gram L)) = ∑ i, ∑ j, (gram L i j)^2 := by
  unfold tr prodMat
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  have e : gram L j i = gram L i j := by
    unfold gram
    exact sum_congr rfl fun k _ => mul_comm _ _
  rw [e, sq]

theorem constant [DecidableEq ι] :
    tr (fun i j : ι => if i=j then 1 else 0) = (Fintype.card ι : ℝ) := by
  simp [tr]

theorem triangular (A B : ℕ → ℕ → ℝ) (h : ∀ i j, i ≤ j → A i j = 0)
    (k : ∀ i j, i ≤ j → B i j = 0) (s : Finset ℕ) (i j : ℕ) (e : i ≤ j) :
    ∑ a ∈ s, A i a * B a j = 0 := by
  apply sum_eq_zero
  intro a _
  by_cases l : i ≤ a
  · rw [h i a l, zero_mul]
  · rw [k a j (by omega), mul_zero]

theorem cycle (u v w : ℝ) (h : u^2 + v^2 = 1) (e : w = (1+u)^2+v^2) :
    (4+4+2*w)/2 = 6+2*u := by nlinarith

theorem third (s : ℝ) (h : s^2 = 1) :
    3*2^3 + 6*2*(1+1+s^2) + 6*s = 60+6*s := by linarith

theorem stratified (x y u v w : ℝ) :
    8*(w*(x+u)+(1-w)*(y+v)) - 9*(w*(x+8*u)+(1-w)*(y+8*v))
    + (w*(x+64*u)+(1-w)*(y+64*v)) = 0 := by ring

theorem portal (g n : ℝ) (h : 0 < g) (hn : 0 ≤ n) :
    4*g^2*(3+n^2)/(3+n)^2 - (8*g^2*n/(3+n))^2/(8*g^2) =
      4*g^2*(3-n^2)/(3+n)^2 := by
  have hg : g ≠ 0 := ne_of_gt h
  have e : 3+n ≠ 0 := by linarith
  field_simp
  <;> ring

theorem hypercharge (k : ℝ) :
    (5*k-2*k)/3 = k := by ring

theorem yukawa (g n : ℝ) (hn : 0 ≤ n) :
    3*(4*g^2/(3+n))+n*(4*g^2/(3+n)) = 4*g^2 := by
  have e : 3+n ≠ 0 := by linarith
  field_simp
  <;> ring
end L381
#print axioms L381.projection
#print axioms L381.commonRay
#print axioms L381.positiveEven
#print axioms L381.split
#print axioms L381.projectedBeta
#print axioms L381.projectedOne
#print axioms L381.betaFloor
#print axioms L381.integrated
#print axioms L381.gap
#print axioms L381.commonExcluded
#print axioms L381.pack
#print axioms L381.moment
#print axioms L381.weighted
#print axioms L381.vacuum
#print axioms L381.clockLine
#print axioms L381.driftRival
#print axioms L381.pairInverse
#print axioms L381.ratios
#print axioms L381.noScale
#print axioms L381.echo
#print axioms L381.delay
#print axioms L381.reversal
#print axioms L381.first
#print axioms L381.second
#print axioms L381.constant
#print axioms L381.triangular
#print axioms L381.cycle
#print axioms L381.third
#print axioms L381.stratified
#print axioms L381.portal
#print axioms L381.hypercharge
#print axioms L381.yukawa
