import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Ports
variable {𝕜 : Type} [Field 𝕜] [CharZero 𝕜]
open Finset
-- The real and imaginary components of the contracted vector are x,y.
theorem positive {H V : Type} [Fintype H] [Fintype V] (x y : H → V → ℝ) :
    0 ≤ ∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k) := by
  have h : (∑ i, ∑ j, ∑ k, (x i k * x j k + y i k * y j k)) =
      ∑ k, ((∑ i, x i k)^2+(∑ j, y j k)^2) := by
    simp only [pow_two, sum_add_distrib, sum_mul, mul_sum]
    congr 1
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, x i k * x j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
    · rw [sum_comm, sum_comm (f := fun k j => ∑ i, y i k * y j k)]
      exact sum_congr rfl (fun _ _ => sum_comm)
  rw [h]
  exact sum_nonneg (fun _ _ => add_nonneg (sq_nonneg _) (sq_nonneg _))
-- A,B are the contractions of growth columns with successor features.
-- For complex data choose B conjugated and G the corresponding Gram.
omit [CharZero 𝕜] in
theorem descent {P Q : Type} [Fintype P] [Fintype Q]
    (A B : P → Q → 𝕜) (G : P → P → 𝕜) (x y : P → 𝕜)
    (iso : ∀ p r, ∑ q, A p q * B r q = G p r) :
    ∑ q, (∑ p, x p * A p q)*(∑ r, y r * B r q) = ∑ p, ∑ r, (x p*y r)*G p r := by
  have aux (p r : P) :
      ∑ q, x p * A p q * (y r * B r q) = (x p*y r)*G p r := by
    rw [← iso, mul_sum]
    exact sum_congr rfl (fun _ _ => by ring)
  simp only [sum_mul, mul_sum]
  conv_rhs => rw [sum_comm]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [sum_comm]
  exact sum_congr rfl (fun j _ => aux j i)

-- An arbitrary number of incomparable tips is incompatible with fixed passivity.
theorem noCopy (t C : ℝ) (h : ∀ n : ℕ, (n:ℝ) * t^2 ≤ C) : t = 0 := by
  by_contra hn
  have a : 0 < t^2 := sq_pos_of_ne_zero hn
  obtain ⟨n,b⟩ := exists_nat_gt (C / t^2)
  exact (not_lt.mpr (h n)) ((div_lt_iff₀ a).mp b)

-- Weighted Schur test via two-sided energy. Covers need no frequency modes.
theorem energyBound {P : Type} [Fintype P] (a : P → P → ℝ) (x y : P → ℝ) (D : ℝ)
    (rows : ∀ i, ∑ j, |a i j| ≤ D) (cols : ∀ j, ∑ i, |a i j| ≤ D) :
    ∑ i, ∑ j, 2*a i j*x j*y i ≤ D*(∑ j, x j^2) + D*(∑ i, y i^2) := by
  have point (i j : P) :
      2*a i j*x j*y i ≤ |a i j| *x j^2 + |a i j| *y i^2 := by
    rcases le_total 0 (a i j) with h|h
    · rw [abs_of_nonneg h]
      nlinarith [mul_nonneg h (sq_nonneg (x j-y i))]
    · rw [abs_of_nonpos h]
      nlinarith [mul_nonneg (neg_nonneg.mpr h) (sq_nonneg (x j+y i))]
  refine le_trans (sum_le_sum fun i _ => sum_le_sum fun j _ => point i j) ?_
  simp only [sum_add_distrib]
  apply add_le_add
  · rw [sum_comm, mul_sum]
    refine sum_le_sum fun j _ => ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (cols j) (sq_nonneg _)
  · rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    rw [← sum_mul]
    exact mul_le_mul_of_nonneg_right (rows i) (sq_nonneg _)

theorem schur (x y D : ℝ) (h : 2*y ≤ D*(D*x)+y) : y ≤ D^2*x := by nlinarith

theorem sharpLimit (B b K : ℝ) (h : ∀ n : ℕ, (n:ℝ)*B^2 ≤ (n+2:ℝ)*K^2-b^2) :
    B^2 ≤ K^2 := by
  by_contra! t
  have a := sub_pos.mpr t
  obtain ⟨n,q⟩ := exists_nat_gt ((2*K^2-b^2)/(B^2-K^2))
  have r := (div_lt_iff₀ a).mp q
  nlinarith [h n]

theorem telescope (x : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ range n, (x j - x (j+1)) = x 0 - x n := by
  induction n with
  | zero => simp
  | succ n ih => rw [sum_range_succ, ih]; ring

theorem growthIso {P Q : Type} [Fintype P] [Fintype Q]
    (x : P → ℝ) (y : Q → ℝ) (g : ℝ)
    (hx : ∑ i, x i = 1) (hy : ∑ j, y j = 1) :
    ∑ i, ∑ j, x i*y j*g = g := by
  simp_rw [← sum_mul, ← mul_sum, hy, mul_one, hx, one_mul]

theorem countShift (a b c : ℤ) : |(a+c)-(b+c)| = |a-b| := by ring_nf
theorem act (n a b c d : ℤ) : n-(a-9*b+16*c-8*d) = n-a+9*b-16*c+8*d := by ring
theorem hidden (g : ℝ) (h : 0 < g) : 2*g^2 ≠ g^2 := by nlinarith [sq_pos_of_pos h]
theorem collinear (p : ℝ) (h : p*(1-p)=0) : p=0 ∨ p=1 := by
  rcases mul_eq_zero.mp h with v|v
  · exact Or.inl v
  · right; linarith
theorem portSplit (d p : ℝ) (h : 0 < d) (q : p*(3+4*d)=3) :
    d*p < 3/4 := by
  have v : 0 < p := pos_of_mul_pos_left (by rw [q]; norm_num : 0 < p*(3+4*d)) (by linarith)
  nlinarith
theorem orthogonalRoutes (p q : ℝ) (h : p+q=1) :
    p^2+2*p*q+q^2=1 := by nlinarith [congrArg (fun v : ℝ => v^2) h]
theorem tagged (m : ℝ) (h : (25+24*m)/49=1) : m=1 := by linarith
theorem active (a u v : ℝ) (h : a+u-v=1) (hu : 0≤u) : a-1≤v := by linarith
theorem shell (L H : ℝ) (h : 2*H=L) : 9*L+16*H=17*L := by linarith
theorem spin (p q : ℝ) (h : p+q=1) :
    (p^2+q^2)^2-(q^2-p^2)^2=(2*p*q)^2 ∧ p^2+q^2+2*p*q=1 := by
  constructor
  · ring
  · linarith [orthogonalRoutes p q h]
theorem bellGain (w c : ℝ) (h : 0<w) (hc : c ≠ 0) :
    w^2 < w^2+(w*c)^2 := by
  exact lt_add_of_pos_right _ (sq_pos_of_ne_zero (mul_ne_zero h.ne' hc))
theorem transfer (s t : ℝ) : (s/40-s/60)*t=s*t/120 := by ring
#print axioms positive
#print axioms descent
#print axioms noCopy
#print axioms energyBound
#print axioms schur
#print axioms sharpLimit
#print axioms telescope
#print axioms growthIso
#print axioms countShift
#print axioms act
#print axioms hidden
#print axioms collinear
#print axioms portSplit
#print axioms orthogonalRoutes
#print axioms tagged
#print axioms active
#print axioms shell
#print axioms spin
#print axioms bellGain
#print axioms transfer
end Ports
