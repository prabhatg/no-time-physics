import Mathlib.Data.Fintype.Perm
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Anomaly
open Finset
-- A nonnegative quadratic restricted to every line. Evaluate at a specific negative slope.
theorem cauchyLine (a b c : ℝ) (ha : 0 < a)
    (h : ∀ t : ℝ, 0 ≤ a*t^2 + 2*b*t + c) : b*b ≤ a*c := by
  have r := mul_nonneg (sq_nonneg a) (h (-b / a))
  have he : a^2 * (a*(-b/a)^2+2*b*(-b/a)+c) = a*(a*c-b*b) := by
    field_simp
    ring
  rw [he] at r
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right r ha)

theorem nullLine (b c : ℝ) (h : ∀ t : ℝ, 0 ≤ 2*b*t+c) : b = 0 := by
  by_contra k
  have g := h ((-c-1)/(2*b))
  rw [mul_div_cancel₀ _ (mul_ne_zero (by norm_num : (2:ℝ) ≠ 0) k)] at g
  linarith

theorem response (z r x : ℝ) (hz : 0 < z) (hx : 0 ≤ x) (h1 : x ≤ 1)
    (h : ∀ t : ℝ, 0 ≤ (1+z*x)*t^2+2*1*t+r) : 1 ≤ (1+z)*r := by
  have g := cauchyLine _ _ _ (show 0 < 1+z*x by positivity) h
  have hr : 0 ≤ r := by simpa using h 0
  nlinarith [mul_nonneg (mul_nonneg hz.le (sub_nonneg.mpr h1)) hr]

theorem squeeze (z r x n : ℝ) (hz : 0 < z) (hx : 0 ≤ x) (hn : x ≤ n)
    (hm : n ≤ 1) (hs : (1+z)*r = 1)
    (h : ∀ t : ℝ, 0 ≤ (1+z*x)*t^2+2*1*t+r) : x = 1 ∧ n = 1 := by
  have g := cauchyLine _ _ _ (show 0 < 1+z*x by positivity) h
  have hr : 0 < r := by
    by_contra! he
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hz.le he]
  have a : 1 ≤ x := by
    by_contra! bad
    nlinarith [mul_pos (mul_pos hz (sub_pos.mpr bad)) hr]
  constructor <;> linarith

-- Apply the saturation argument in every test direction. a,b,d are mixed entries
-- on w,v of M-I, I-X, and D. P denotes positivity of the corresponding pencils.
theorem rigid (z r x n a b d c e f : ℝ) (hz : 0 < z) (hx : 0 ≤ x) (hn : x ≤ n)
    (hm : n ≤ 1) (hs : (1+z)*r = 1)
    (h : ∀ t : ℝ, 0 ≤ (1+z*x)*t^2+2*1*t+r)
    (mass : ∀ t : ℝ, 0 ≤ (1-n)*t^2+2*a*t+c)
    (plus : ∀ t : ℝ, 0 ≤ (n-x)*t^2+2*(b+2*d)*t+e)
    (minus : ∀ t : ℝ, 0 ≤ (n-x)*t^2+2*(b-2*d)*t+f) :
    a = 0 ∧ b = 0 ∧ d = 0 := by
  obtain ⟨ex,en⟩ := squeeze z r x n hz hx hn hm hs h
  subst x; subst n
  simp only [sub_self, zero_mul, zero_add] at mass plus minus
  have hp := nullLine _ _ plus
  have hq := nullLine _ _ minus
  exact ⟨nullLine _ _ mass, by linarith, by linarith⟩

theorem drift (n x d : ℝ) (he : n = x)
    (p : 0 ≤ n-x+2*d) (q : 0 ≤ n-x-2*d) : d = 0 := by linarith
theorem errorBudget (r z x δ : ℝ) (hz : 0 < z) (hx : 0 ≤ x)
    (upper : (1+z)*r ≤ 1+δ*(1+z)) (lower : 1 ≤ (1+z*x)*r) :
    z*(1-x)*(1+δ*(1+z)) ≤ δ*(1+z)^2 := by
  have ha := mul_le_mul_of_nonneg_left upper (show 0 ≤ 1+z*x by positivity)
  have hb := mul_le_mul_of_nonneg_left lower (show 0 ≤ 1+z by positivity)
  linarith

theorem ratioSum (k ε : ℝ) (h : (k^2+1)*(1-ε) ≤ 2*k*(1+ε)) :
    (k-1)^2 ≤ ε*(k+1)^2 := by linarith

theorem nullCollapse (u v w : ℝ) (h : ∀ t : ℝ, 0 ≤ (2-2*u)*t^2+2*(v-w)*t+2)
    (h1 : u = 1) : v = w := by
  subst u
  have e : v-w = 0 := nullLine _ 2 (fun t => by simpa using h t)
  linarith

theorem pole (a z : ℝ) (ha : 0 < a) (hz : 0 ≤ z) (e : 4*z*(z+4)=a^2) :
    0 < z ∧ z < a^2/16 := by
  have h : 0 < z := by
    by_contra! h
    have b : z=0 := by linarith
    nlinarith [sq_pos_of_pos ha]
  exact ⟨h,by nlinarith [sq_pos_of_pos h]⟩

theorem safe (a z s : ℝ) (ha : 0 < a) (hz : 0 ≤ z)
    (e : 4*z*(z+4)=a^2) (h : 4*s=a) : z < (2*s)^2 := by
  obtain ⟨_,u⟩ := pole a z ha hz e
  subst a
  linarith

theorem noiseGain (u v w : ℝ) (g : 0 ≤ u) (p : u ≤ 1/2)
    (eq : v = w+u*v) (hv : 0 ≤ v) : 0 ≤ w ∧ v ≤ 2*w ∧ w ≤ v := by
  have a := mul_nonneg g hv
  have b := mul_le_mul_of_nonneg_right p hv
  exact ⟨by linarith,by linarith,by linarith⟩

theorem clock (a : ℝ) (ha : 0 ≤ a) : (Real.sqrt a - 1)^2 ≤ (a-1)^2 := by
  have h : 1 ≤ (Real.sqrt a + 1)^2 := by nlinarith [Real.sqrt_nonneg a]
  calc
    _ ≤ (Real.sqrt a-1)^2*(Real.sqrt a+1)^2 := by
      simpa using mul_le_mul_of_nonneg_left h (sq_nonneg (Real.sqrt a-1))
    _ = (a-1)^2 := by
      rw [←mul_pow, show (Real.sqrt a-1)*(Real.sqrt a+1) = a-1 by nlinarith [Real.sq_sqrt ha]]

theorem proper (u v b : ℝ) (h : 0 < b) : (u*b)*(v/b)=u*v := by field_simp; ring

theorem vectorAxial (r l : ℤ) (h : r+l=0) : r-l=2*r := by omega
theorem pump (n k : ℤ) : n*k- n*(-k)=2*n*k := by ring
theorem screening (m s E φ : ℝ) (h : E=s+m*φ) :
    E^2 = s^2+2*m*s*φ+m^2*φ^2 := by rw [h]; ring
theorem anomaly (m E div : ℝ) (h : div=m*E) : m*div=m^2*E := by rw [h];ring
theorem staticEnergy (q m v : ℝ) (hm : 0 < m) (h : 4*m*v=q^2) :
    2*v=q^2/(2*m) := by field_simp;linarith
theorem energyBalance (E ht m p D dx dt : ℝ) (eom : D=dx-m*E)
    (drive : dt=ht+m*p) : p*D+E*dt-p*dx = E*ht := by rw [eom,drive];ring

theorem conditionalRisk {ι : Type} (s : Finset ι) (x : ι → ℝ) (μ y : ℝ)
    (h : ∑ i ∈ s, (x i - μ) = 0) :
    ∑ i ∈ s, (x i-y)^2 = (∑ i ∈ s, (x i-μ)^2)+s.card*(μ-y)^2 := by
  calc
    _ = ∑ i ∈ s, ((x i-μ)^2 + (μ-y)^2+2*(x i-μ)*(μ-y)) :=
      sum_congr rfl (fun i _ => by ring)
    _ = _ := by rw [sum_add_distrib,sum_add_distrib,←sum_mul,←mul_sum,h];simp
-- Current commutator of shifts on a finite band, evaluated on occupations.
theorem edgeTerm (k n : ℕ) (f : ℕ → ℤ) :
    (∑ i ∈ range n, (f i-f (k+i))) =
     (∑ i ∈ range k, f i)-(∑ i ∈ range k, f (n+i)) := by
  have a := sum_range_add f n k
  have b := sum_range_add f k n
  rw [Nat.add_comm k n] at b
  rw [sum_sub_distrib]
  linarith

theorem filled (k n : ℕ) (f : ℕ → ℤ)
    (low : ∀ i < k, f i = 1) (high : ∀ i < k, f (n+i) = 0) :
    (∑ i ∈ range n, (f i-f (k+i))) = (k : ℤ) := by
  have a : (∑ i ∈ range k, f i) = ∑ _i ∈ range k, (1:ℤ) :=
    sum_congr rfl (fun i hi => low i (mem_range.mp hi))
  have b : (∑ i ∈ range k, f (n+i)) = 0 :=
    sum_eq_zero (fun i hi => high i (mem_range.mp hi))
  rw [edgeTerm,a,b]
  simp
variable {k : ℕ}
abbrev Rank (k : ℕ) := Equiv.Perm (Fin k)
def isChain (p : Rank k × Rank k) :=
  ∀ i j, p.1 i ≤ p.1 j ↔ p.2 i ≤ p.2 j

theorem rank_unique (p : Rank k × Rank k) : isChain p ↔ p.1 = p.2 := by
  constructor
  · intro h
    apply Equiv.ext
    intro i
    have congr : univ.filter (fun j => p.1 j < p.1 i) =
        univ.filter (fun j => p.2 j < p.2 i) := by
      ext j
      simp only [mem_filter,mem_univ,true_and,lt_iff_not_ge,h i j]
    have count (a : Rank k) :
        (univ.filter (fun j => a j < a i)).card = (a i).val := by
      let f := fun j : Fin k => if j < a i then 1 else 0
      have eq := Equiv.sum_comp a f
      rw [show (∑ j : Fin k, f (a j)) = (univ.filter (fun j => a j < a i)).card by
        simp [f,← sum_filter]] at eq
      rw [eq]
      have sub : (univ.filter (fun j => j < a i)).card = (a i).val := by
        rw [← Finset.card_range (a i).val]
        refine Finset.card_bij (fun j _ => j.val) ?_ ?_ ?_
        · intro j hj
          exact mem_range.mpr (mem_filter.mp hj).2
        · exact fun _ _ _ _ he => Fin.ext he
        · intro j hj
          have h := mem_range.mp hj
          exact ⟨⟨j,lt_trans h (a i).isLt⟩,mem_filter.mpr ⟨mem_univ _,h⟩,rfl⟩
      simpa [f,← sum_filter] using sub
    apply Fin.ext
    rw [← count p.1,← count p.2,congr]
  · intro h i j
    rw [h]

theorem orders : Fintype.card (Rank k × Rank k) = (Nat.factorial k)^2 := by
  simp [Rank, Fintype.card_perm,pow_two]
open Classical in
theorem chains :
    Fintype.card {p : Rank k × Rank k // isChain p} = Nat.factorial k := by
  let e : Rank k ≃ {p : Rank k × Rank k // isChain p} :=
    { toFun := fun a => ⟨(a,a), (rank_unique _).mpr rfl⟩
      invFun := fun p => p.val.1
      left_inv := fun _ => rfl
      right_inv := by
        intro p
        apply Subtype.ext
        exact Prod.ext rfl ((rank_unique p.val).mp p.property) }
  rw [← Fintype.card_congr e]
  simp [Rank,Fintype.card_perm]

theorem subdivision {ι Z : Type} [CommGroup Z] (s : Finset ι) (z : ι → Z)
    (w a b : ι → ℤ) (h : ∀ i ∈ s, w i = a i + b i) :
    (∏ i ∈ s, z i^w i) = (∏ i ∈ s, z i^a i)*(∏ i ∈ s, z i^b i) := by
  rw [←prod_mul_distrib]
  exact prod_congr rfl (fun i hi => by rw [h i hi,zpow_add])
theorem ribbon {G : Type} [Group G] (a b c : G) :
    (a*b⁻¹)*(b*c⁻¹)=a*c⁻¹ := by simp [mul_assoc]
theorem transported {G : Type} [Group G] (a b c d : G) :
    (a*c)*(b*d)⁻¹ = (a*(c*d⁻¹)*a⁻¹)*(a*b⁻¹) := by simp [mul_inv_rev,mul_assoc]
end Anomaly
#print axioms Anomaly.cauchyLine
#print axioms Anomaly.nullLine
#print axioms Anomaly.response
#print axioms Anomaly.squeeze
#print axioms Anomaly.rigid
#print axioms Anomaly.drift
#print axioms Anomaly.errorBudget
#print axioms Anomaly.ratioSum
#print axioms Anomaly.nullCollapse
#print axioms Anomaly.pole
#print axioms Anomaly.safe
#print axioms Anomaly.noiseGain
#print axioms Anomaly.clock
#print axioms Anomaly.proper
#print axioms Anomaly.vectorAxial
#print axioms Anomaly.pump
#print axioms Anomaly.screening
#print axioms Anomaly.anomaly
#print axioms Anomaly.staticEnergy
#print axioms Anomaly.energyBalance
#print axioms Anomaly.conditionalRisk
#print axioms Anomaly.edgeTerm
#print axioms Anomaly.filled
#print axioms Anomaly.rank_unique
#print axioms Anomaly.orders
#print axioms Anomaly.chains
#print axioms Anomaly.subdivision
#print axioms Anomaly.ribbon
#print axioms Anomaly.transported
