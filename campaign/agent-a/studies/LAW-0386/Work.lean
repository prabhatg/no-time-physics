import Mathlib

noncomputable section
namespace L386

def moment (a b x : ℝ) :=
  (1 - 2*a + 4*b) + (-9+38*a-156*b)*x +
  (16-132*a+944*b)*x*(x+1)/2 + (-8+160*a-2072*b)*x*(x+1)*(x+2)/6 +
  (-64*a+1920*b)*x*(x+1)*(x+2)*(x+3)/24 -
  640*b*x*(x+1)*(x+2)*(x+3)*(x+4)/120

theorem factorIR (a b x : ℝ) :
    moment a b x = -(2*x-1)*(x-1)*(2*x-3)*(1+2*a*(x-1)+4*b*(x-1)^2)/3 := by
  unfold moment
  ring

theorem cancellations (a b : ℝ) :
    moment a b (1/2)=0 ∧ moment a b 1=0 ∧ moment a b (3/2)=0 := by
  simp only [factorIR]
  refine ⟨?_, ?_, ?_⟩ <;> ring

def repair (k h : ℝ) := h + k * max (-h) 0

theorem repair_pos (k h : ℝ) (hk : 1 ≤ k) : 0 ≤ repair k h := by
  unfold repair
  have t := mul_nonneg (sub_nonneg.mpr hk) (le_max_right (-h) 0)
  linarith [le_max_left (-h) 0]

theorem threshold (k h : ℝ) (hh : h < 0) (hp : 0 ≤ repair k h) : 1 ≤ k := by
  unfold repair at hp
  rw [max_eq_left (by linarith : 0 ≤ -h)] at hp
  by_contra! hx
  nlinarith [mul_pos (sub_pos.mpr hx) (neg_pos.mpr hh)]

theorem minimal (h b : ℝ) (hb : 0 ≤ b) (hp : 0 ≤ h+b) :
    max (-h) 0 ≤ b := max_le (by linarith) hb

theorem pickTerm (x y s : ℝ) (hs : 0 < s) (hy : 0 < y) :
    0 < y*s / ((x+s)^2 + y^2) := by positivity

theorem mass_shift (x m : ℝ) (hx : 0 < x) (hm : 0 ≤ m) : x+m ≠ 0 := by linarith

theorem inverse_sign (x y : ℝ) (hy : 0 < y) :
    -y/(x^2+y^2) < 0 := div_neg_of_neg_of_pos (neg_neg_of_pos hy) (by positivity)

theorem sum_squares {n : ℕ} (p a b : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) :
    0 ≤ ∑ i, p i * ((a i)^2 + (b i)^2) :=
  Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (add_nonneg (sq_nonneg _) (sq_nonneg _)))

theorem response {n : ℕ} (f a b : Fin n → ℝ) :
    ∑ i, ∑ j, f i * f j * (a i * a j + b i * b j) =
    (∑ i, f i * a i)^2 + (∑ i, f i * b i)^2 := by
  simp only [sq, Finset.sum_mul, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

theorem compose_weight (a b : ℝ) : (a*b)^2=a^2*b^2 := by ring

theorem windows (r : ℝ) :
    5*((4*r)^2-(3*r)^2)=7*((3*r)^2-(2*r)^2) ∧
    19*((4*r)^3-(3*r)^3)=37*((3*r)^3-(2*r)^3) := by
  constructor <;> ring

theorem tick_copy (a b f : ℝ) (h : b ≠ 0) : (f/b)*(b*a)=f*a := by
  field_simp <;> ring

theorem lens_poly (h d : ℝ) :
    (h+d/2)^3 - 3*d*(h+d/2)^2/4 + d^3/16 = h^3+3*d*h^2/4 := by ring

theorem rate_one (d x y : ℝ) (hd : 0 < d) (h : x < y) :
    (2*x-d)*(y-d) - (2*y-d)*(x-d) > 0 := by
  nlinarith [mul_pos hd (sub_pos.mpr h)]

theorem threshold_sigma (e : ℝ) : 3*e ≤ (1:ℝ)/3 ↔ e ≤ 1/9 := by constructor <;> intro h <;> linarith

end L386
#print axioms L386.factorIR
#print axioms L386.cancellations
#print axioms L386.repair_pos
#print axioms L386.threshold
#print axioms L386.minimal
#print axioms L386.pickTerm
#print axioms L386.mass_shift
#print axioms L386.inverse_sign
#print axioms L386.sum_squares
#print axioms L386.response
#print axioms L386.compose_weight
#print axioms L386.windows
#print axioms L386.tick_copy
#print axioms L386.lens_poly
#print axioms L386.rate_one
#print axioms L386.threshold_sigma
