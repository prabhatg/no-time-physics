import Mathlib
namespace L505
open Finset
theorem cutNegative (a : ℝ) : a*1^2 + 2*1*(-(a+1)/2) < 0 := by linarith
theorem twoLayer {ι : Type} (s : Finset ι) (R : ι → ι → ℝ) (f : ι → ℝ)
    (h : ∃ i ∈ s, ∑ j ∈ s, R i j*f j ≠ 0) :
    0 < ∑ i ∈ s, (∑ j ∈ s, R i j*f j)^2 := by
  obtain ⟨i, hi, hn⟩ := h
  exact sum_pos' (fun _ _ => sq_nonneg _) ⟨i, hi, sq_pos_of_ne_zero hn⟩

theorem evenRival (x : ℝ) (n : ℕ) : |x|^(2*n)=x^(2*n) := by
  rw [pow_mul, sq_abs, pow_mul]

theorem reflectScalar (x y : ℝ) :
    (1+x^2)*(1+y^2) - (1+x*y)^2=(x-y)^2 := by ring

theorem spectator (k h1 h2 h3 h4 h5 h6 d : ℝ)
    (a : k*h1 ≤ d) (b : k*h2 ≤ d) (c : k*h3 ≤ d)
    (e : k*h4 ≤ d) (f : k*h5 ≤ d) (g : k*h6 ≤ d) :
    (k/6)*(h1+h2+h3+h4+h5+h6) ≤ d := by linarith

theorem clockWeights (a b v : ℝ) (h : a > 0) (w : v ≥ 0) (p : a*v^2=b) :
    v=1 ↔ b=a := by
  constructor
  · intro e
    rw [e] at p
    linarith
  · intro e
    have q : a*(v^2-1)=0 := by linarith
    have t := (mul_eq_zero.mp q).resolve_left (ne_of_gt h)
    nlinarith

theorem matching (u v : ℝ) (h : u > 0) (w : v ≥ 0) :
    u*v^2=u ↔ v=1 := by
  constructor
  · intro p
    exact (clockWeights u u v h w p).mpr rfl
  · intro e
    rw [e]
    ring

theorem besselPair (i j a b : ℝ) (h : i < j) (z : 0 < a) (w : 0 < b) :
    (j-i)*((i+1)-(j+1))*a*b < 0 := by
  have hh : 0 < (j-i)^2*a*b := by
    have : 0 < j-i := sub_pos.mpr h
    positivity
  linarith

noncomputable def K (a p c : ℝ) := a*c/6+p*(1/4+c/12)
noncomputable def L (a p c d : ℝ) := -a*(c/45+d/30)-p*(1/48+29*c/720+d/20)
theorem low (a p c d : ℝ) :
    L a p c d + K a p c/3 =
    a*((c-d)/30)+p*((1-c)/16+(c-d)/20) := by
  unfold L K
  ring
theorem high (a p c d : ℝ) :
    -(L a p c d + K a p c/12) =
    a*(c/120+d/30)+p*(c/30+d/20) := by
  unfold L K
  ring

theorem enclosure (a p c d : ℝ) (ha : 0 < a) (hp : 0 < p)
    (hc : 0 < c) (hu : c < 1) (hd : 0 < d) (hb : d < c) :
    0 < K a p c ∧ -K a p c/3 < L a p c d ∧ L a p c d < -K a p c/12 := by
  have t : 0 < c-d := sub_pos.mpr hb
  have s : 0 < 1-c := sub_pos.mpr hu
  have l : 0 < L a p c d + K a p c/3 := by
    rw [low]
    positivity
  have u : 0 < -(L a p c d + K a p c/12) := by
    rw [high]
    positivity
  exact ⟨by unfold K; positivity, by linarith, by linarith⟩

theorem average {ι : Type} (s : Finset ι) (w f g : ι → ℝ) (ne : s.Nonempty)
    (hw : ∀ i ∈ s, 0 < w i) (h : ∀ i ∈ s, f i < g i) :
    ∑ i ∈ s, w i*f i < ∑ i ∈ s, w i*g i := by
  exact sum_lt_sum_of_nonempty ne fun i hi => mul_lt_mul_of_pos_left (h i hi) (hw i hi)

theorem ratio (k l : ℝ) (h : 0 < k) (b : -k/3 < l) (c : l < -k/12) :
    -(1:ℝ)/3 < l/k ∧ l/k < -1/12 := by
  exact ⟨(lt_div_iff₀ h).mpr (by linarith), (div_lt_iff₀ h).mpr (by linarith)⟩

theorem pole (k l r : ℝ) (h : 0 < k) (e : -2*k*r+2*l=0) :
    r=l/k := by
  apply (eq_div_iff (ne_of_gt h)).mpr
  linarith

theorem lightLog : (-(11:ℝ)/180)/(1/3) = -11/60 := by norm_num
theorem ratios : (-(11:ℝ)/60)/(-1/3)=11/20 := by norm_num
theorem matter (r : ℝ) (h : 2*r+1/3= -1/3) : r= -1/3 := by linarith
theorem heavyScale (n m : ℝ) (h : m > 0) :
    n/(8*m^4) > 1 ↔ n > 8*m^4 := by
  rw [gt_iff_lt, lt_div_iff₀ (by positivity : 0 < 8*m^4)]
  simp
theorem tastes (n : ℕ) (h : 0 < n) : 4*n ≥ 4 := by omega
theorem running (n : ℕ) (h : 2 ≤ n) :
    4*(n:ℝ)*0.0009368 > 0.005933 := by
  have t : (2:ℝ) ≤ n := by exact_mod_cast h
  linarith
theorem axisWeight (c : ℝ) (h : c < 1) : 0 < (3-c)/24 := by linarith

theorem selective (c t p : ℝ) (hc : c < 1) (ht : c < t) :
    p/4 + ((3-c)/24)*c < p/4 + ((3-c)/24)*t := by
  linarith [mul_lt_mul_of_pos_left ht (axisWeight c hc)]

theorem selectedSpeed (B E v : ℝ) (hb : 0 < B) (he : B < E) (hv : E*v^2=B) :
    v < 1 := by
  by_contra! h
  have t : 1 ≤ v^2 := by nlinarith
  have p : 0 < E := by linarith
  nlinarith

theorem bias (x : ℝ) (n : ℕ) :
    Real.exp x ^n * Real.exp (-x) ^n = 1 := by
  rw [← mul_pow, ← Real.exp_add, add_neg_cancel, Real.exp_zero, one_pow]

theorem axisSum (w f : ℝ) (h : 0 < w) (a : f < 1) :
    w*f < w := by nlinarith

end L505

#print axioms L505.cutNegative
#print axioms L505.twoLayer
#print axioms L505.evenRival
#print axioms L505.reflectScalar
#print axioms L505.spectator
#print axioms L505.clockWeights
#print axioms L505.matching
#print axioms L505.besselPair
#print axioms L505.low
#print axioms L505.high
#print axioms L505.enclosure
#print axioms L505.average
#print axioms L505.ratio
#print axioms L505.pole
#print axioms L505.lightLog
#print axioms L505.ratios
#print axioms L505.matter
#print axioms L505.heavyScale
#print axioms L505.tastes
#print axioms L505.running
#print axioms L505.axisWeight
#print axioms L505.selective
#print axioms L505.selectedSpeed
#print axioms L505.bias
#print axioms L505.axisSum
