import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
open Real Finset Filter MeasureTheory
namespace Marks

-- Null transverse vectors v,w with w = t v + d z. k = v·w, j = v·z, q = z².
theorem divisible (t d k j q : ℤ) (hw : 2*t*d*j+d^2*q=0) (hk : k=d*j) :
    d^2 ∣ 2*t*k := by
  use -q
  rw [hk]; linarith

-- Height K = ac/(2ml) or 8ac/(ml), y is 1/s or Q.
noncomputable def fee (K : ℝ) (j : ℕ) :=
    if (2:ℝ)^j ≤ K then K ^ (1/2:ℝ) * (√2)^j else 0

theorem ladder (n : ℕ) :
    ∑ j ∈ range n, (√2)^j = ((√2)^n-1)*(1+√2) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ih, pow_succ]
    nlinarith [congrArg (fun x : ℝ => (√2)^n*x) (sq_sqrt (by norm_num : (0:ℝ) ≤ 2))]

theorem cap (K : ℝ) (hk : 0 ≤ K) (n : ℕ) :
    ∑ j ∈ range n, fee K j ≤ (2+√2)*K := by
  induction n with
  | zero => simp only [range_zero, sum_empty]; positivity
  | succ n ih =>
    by_cases h : (2:ℝ)^n ≤ K
    · have hb : (√2)^n ≤ √K := by
        have he : (√2)^n = √((2:ℝ)^n) := by
          have l : ((√2)^n)^2=(2:ℝ)^n := by rw [←pow_mul, mul_comm, pow_mul, Real.sq_sqrt (by norm_num)]
          exact (Real.sqrt_sq (show 0≤(√2)^n by positivity)).symm.trans (congrArg Real.sqrt l)
        rw [he]
        exact Real.sqrt_le_sqrt h
      have hsum : ∑ j ∈ range (n+1), fee K j ≤
           ∑ j ∈ range (n+1), √K * (√2)^j := by
        apply sum_le_sum; intro j _
        unfold fee
        rw [←Real.sqrt_eq_rpow]
        split
        · exact le_rfl
        · positivity
      apply hsum.trans
      rw [←mul_sum, ladder, pow_succ]
      have hc := mul_le_mul_of_nonneg_left hb (show 0 ≤ √K*√2*(1+√2) by positivity)
      have a := sq_sqrt (show (0:ℝ) ≤ 2 by norm_num)
      have b := sq_sqrt hk
      have h1 : √K*(√K*√2*(1+√2))=(2+√2)*K := by
        calc
          _ = (√K)^2*((√2)^2+√2) := by ring
          _ = _ := by rw [a,b]; ring
      nlinarith [show 0 ≤ √K*(1+√2) by positivity]
    · rw [sum_range_succ,fee, if_neg h,add_zero]
      exact ih

-- Summing the amplified packing bill before integrating the height profile
variable {Ω : Type*} [MeasurableSpace Ω]
theorem integrated (μ : Measure Ω) (K : Ω → ℝ) (hk : ∀ x, 0 ≤ K x)
    (hi : Integrable K μ) (p : ℕ → ℝ) (hp : 0 ≤ p)
    (hf : ∀ j, Integrable (fun x => fee (K x) j) μ)
    (pack : ∀ j, p j ≤ ∫ x, fee (K x) j ∂μ) :
    Summable p := by
  apply summable_of_sum_le (c:=∫ x, (2+√2)*K x ∂μ) hp
  intro s
  let n := s.sup id + 1
  have sub : s ⊆ range n := by
    intro i h
    exact mem_range.mpr (Nat.lt_succ_of_le (le_sup (f:=id) h))
  calc
    _ ≤ ∑ j ∈ range n, p j := sum_le_sum_of_subset_of_nonneg sub (fun i _ _ => hp i)
    _ ≤ ∑ j ∈ range n, ∫ x, fee (K x) j ∂μ := sum_le_sum (fun i _ => pack i)
    _ ≤ _ := by
      rw [← integral_finset_sum _ (fun i _ => hf i)]
      exact integral_mono (integrable_finset_sum _ (fun i _ => hf i))
        (hi.const_mul _) (fun x => cap (K x) (hk x) n)

-- Incoming boost k⁰ = u. Outgoing v = A/4*(u ρ² + 1/u).
theorem annulus (u A : ℝ) (hu : 0<u) (ha : 0<A) :
    (8/A-1/u)/u-(4/A-1/u)/u=4/(A*u) := by
  field_simp
  ring

theorem area (c A : ℝ) (ha : 0<A) :
    (∫ u in (1:ℝ)..2, c*2*π*u*(π*(4/(A*u))))=8*π^2*c/A := by
  have h : ∀ u ∈ Set.uIcc (1:ℝ) 2,
      c*2*π*u*(π*(4/(A*u)))=8*π^2*c/A := by
    intro u hu
    rw [Set.uIcc_of_le (by norm_num)] at hu
    have hp : 0<u := lt_of_lt_of_le (by norm_num : (0:ℝ)<1) hu.1
    field_simp; ring
  rw [intervalIntegral.integral_congr h, intervalIntegral.integral_const]
  simp; ring

theorem tile (b s N C : ℝ) (h : 0<s)
    (hit : C*b ≤ s*N) : C*b/s^3 ≤ N/s^2 := by
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_right hit (sq_nonneg s)]

#print axioms divisible
#print axioms ladder
#print axioms cap
#print axioms integrated
#print axioms annulus
#print axioms area
#print axioms tile

-- For null w_i = t_i v + D z_i, x is their dot and q = (t₂ z₁ - t₁ z₂)².
theorem pair (d t u x q : ℤ) (unit : IsCoprime d (2*t*u))
    (norm : -2*t*u*x = d^2*q) : d^2 ∣ x := by
  apply unit.pow_left.dvd_of_dvd_mul_left
  exact ⟨-q, by linarith⟩

-- Recheck the spherical cap constant for neighbors separated by index d.
theorem packing (d r s n : ℝ) (_hd : 0 < d) (hr : 0 < r) (hs : 0 ≤ s)
    (hit : d^2 ≤ s*r^2)
    (area : n * (d / (2*√2*r))^2 ≤ (√s + d/(2*√2*r))^2) :
    n*d^2 ≤ 32*s*r^2 := by
  have h2 := sq_sqrt (show 0 ≤ (2:ℝ) by norm_num)
  have e : (d/(2*√2*r))^2=d^2/(8*r^2) := by
    rw [div_pow, mul_pow, mul_pow, h2]; ring
  have a : (d/(2*√2*r))^2 ≤ s := by
    rw [e, div_le_iff₀ (by positivity)]
    nlinarith [mul_nonneg hs (sq_nonneg r)]
  have b : n * (d/(2*√2*r))^2 ≤ 4*s :=
    area.trans (by nlinarith [sq_sqrt hs, sq_nonneg (√s-d/(2*√2*r))])
  rw [e, ←mul_div_assoc, div_le_iff₀ (by positivity)] at b
  linarith

theorem multiplier (r : ℝ) (hr : 0 < r) (k : ℕ) :
    (r^k/r^2)/r^2 = r^k/r^4 := by field_simp; ring

#print axioms pair
#print axioms packing
#print axioms multiplier
end Marks
