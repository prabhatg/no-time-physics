import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open MeasureTheory Finset
namespace IntervalCount

-- Completion of the square for a unit-density causal diamond.
theorem vol : 2 * (∫ t in (0:ℝ)..1/2, 4*Real.pi/3 * t^3) = Real.pi/24 := by
  rw [intervalIntegral.integral_const_mul,integral_pow]
  norm_num
  ring

-- Chebyshev for the squared relative count error and any dominated failure indicator.
variable {Ω : Type*} [MeasurableSpace Ω]
theorem tail (μ : Measure Ω) (N bad : Ω → ℝ) (d : ℝ) (hd : 0<d)
    (claims : ∀ x, bad x=0 ∨ bad x=1 ∧ d≤|N x-1|)
    (i : Integrable bad μ) (v : Integrable (fun x => (N x-1)^2) μ) :
    d^2*(∫ x, bad x ∂μ) ≤ ∫ x, (N x-1)^2 ∂μ := by
  rw [← integral_const_mul]
  apply integral_mono (i.const_mul _) v
  intro x
  dsimp
  rcases claims x with h|⟨h,e⟩
  · rw [h, mul_zero]
    positivity
  · rw [h, mul_one]
    simpa only [sq_abs] using pow_le_pow_left₀ hd.le e 2

-- Product of nonincreasing radius and nondecreasing intersection volume.
theorem variation (r f : ℕ → ℝ) (M : ℝ) (n : ℕ)
    (h : ∀ i, 0 ≤ r (i+1) ∧ r (i+1) ≤ r i ∧ r i ≤ 1)
    (k : ∀ i, 0 ≤ f i ∧ f i ≤ f (i+1) ∧ f (i+1) ≤ M) :
    (∑ i ∈ range n, |r (i+1)*f (i+1)-r i*f i|) ≤ 2*M := by
  let g := fun i => f i - r i * M
  have a : ∀ i, |r (i+1)*f (i+1)-r i*f i| ≤ g (i+1) - g i := by
    intro i
    obtain ⟨x,y,z⟩ := h i
    obtain ⟨u,v,w⟩ := k i
    unfold g
    rw [abs_le]
    constructor <;> nlinarith [mul_nonneg (sub_nonneg.mpr y) (show 0≤M-f i by linarith),
      mul_nonneg (show 0≤1-r (i+1) by linarith) (sub_nonneg.mpr v)]
  have b := sum_le_sum (s:=range n) (fun i _ => a i)
  rw [sum_range_sub] at b
  apply b.trans
  unfold g
  obtain ⟨u,v,w⟩ := k n
  have H : 0 ≤ M := by linarith
  nlinarith [mul_le_mul_of_nonneg_right (h 0).2.2 H,
    mul_nonneg (le_trans (h n).1 (h n).2.1) H, (k 0).1]

-- Reconstruct normalized time from two squared chord readings.
theorem read (T t q : ℝ) (h : 0<T) :
    (T^2 + (t^2-q) - ((T-t)^2-q))/(2*T^2)=t/T := by
  field_simp
  ring

theorem norm (T k q : ℝ) (h : 0<T) :
    (k/T)^2-(k^2-q)/T^2=q/T^2 := by
  field_simp

-- d and e denote squared radii. m denotes squared Euclidean displacement.
theorem pair (x y : ℝ) :
    2*x^2+2*y^2-(x-y)^2=(x+y)^2 := by ring

theorem arm (x y t u T : ℝ) (h : 0<T) (w : 0<t+u) :
    (2*(x/T)^2+2*(y/T)^2-((x-y)/T)^2)/(t/T+u/T)^2=((x+y)/(t+u))^2 := by
  rw [← add_div]
  field_simp
  ring

theorem velocity (L v a b k : ℝ) (h : a≠b) :
    ((L+v*(a-k))-(L+v*(b-k)))/(a-b)=v := by
  rw [div_eq_iff (sub_ne_zero.mpr h)]
  ring

-- Ambient transformation with shear parameter s.
theorem special (B C t q s : ℝ) :
    2*(B+2*s*t-2*s^2*C)*C + (t-2*s*C)^2-q = 2*B*C+t^2-q := by ring
theorem axial (a u v : ℝ) (h : 1+a*u ≠ 0) (k : 1+a*v ≠ 0) :
    u/(1+a*u) - v/(1+a*v) = (u-v)/((1+a*u)*(1+a*v)) := by
  field_simp
  ring
theorem common (p w : ℝ) (_hp : 0≤p) (hw : p≤w) (hh : 0<w) :
    p/w ≤ 1 ∧ w*(p/w)=p := by
  constructor
  · exact (div_le_one hh).mpr hw
  · field_simp

#print axioms vol
#print axioms tail
#print axioms variation
#print axioms read
#print axioms norm
#print axioms pair
#print axioms arm
#print axioms velocity
#print axioms special
#print axioms axial
#print axioms common
end IntervalCount
