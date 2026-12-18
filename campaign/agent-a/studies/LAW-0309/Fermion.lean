import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Fermion
open Finset
-- Isolate the analytic inputs to the zero count: signed imaginary part
-- and strict positivity on the real physical sheet.
theorem noZero (x y re im a b h : ℝ) (cut : y = 0 → 0 < x)
    (pos : 0 < h) (imag : a*im + b*re = -y*h)
    (axis : y = 0 → 0 < x → 0 < a*re-b*im) :
    ¬ (re=0 ∧ im=0) := by
  rintro ⟨r,i⟩
  have s : y=0 := by
    have g : -y*h=0 := by rw [← imag,r,i];ring
    exact neg_eq_zero.mp ((mul_eq_zero.mp g).resolve_right pos.ne')
  have j := axis s (cut s)
  rw [r,i] at j
  linarith

theorem positiveIntegrand (x a b : ℝ) (hx : 0<x) (hb : b ≠ 0) (h : x≠2) :
    0 < x*(2-x)^2/((x+a)^2+b^2) := by
  have v : 2-x≠0 := sub_ne_zero.mpr (Ne.symm h)
  exact div_pos (mul_pos hx (sq_pos_of_ne_zero v))
    (add_pos_of_nonneg_of_pos (sq_nonneg _) (sq_pos_of_ne_zero hb))

theorem stieltjes (x z : ℝ) :
    (z+2)*x*(2-x) = x*(2-x)^2+(x+z)*x*(2-x) := by ring

theorem singleCone (q h : ℝ) (u : h≠0) :
    q/h^2=0 ↔ q=0 := by
  rw [div_eq_zero_iff]; simp [u]

theorem energyBranches (w k : ℝ) :
    w^2-k^2=0 ↔ w=k ∨ w= -k := by
  rw [sq_sub_sq, mul_eq_zero, sub_eq_zero, add_eq_zero_iff_eq_neg, or_comm]

theorem naiveCorners (a b x y : ℝ) (s : x^2+a^2=1) (t : y^2+b^2=1)
    (zero : x^2+y^2=0) : (a=1 ∨ a= -1) ∧ (b=1 ∨ b= -1) := by
  constructor
  · apply (energyBranches a 1).mp; nlinarith [sq_nonneg y]
  · apply (energyBranches b 1).mp; nlinarith [sq_nonneg x]

theorem wilson (c k : ℝ) (a : c ≤ 1) (b : k ≤ 1)
    (zero : 6-4*k-(4-2*k)*c=0) : c=1 ∧ k=1 := by
  have t : 0≤(1-k)*(1-c) := mul_nonneg (by linarith) (by linarith)
  constructor <;> nlinarith

-- Arbitrary paired sample space. The two indicators sum to one in each orbit.
theorem parity {S O : Type} (ref : S → S) (order : S → O)
    (sign : S → ℝ) (predict : O → ℝ) (same : ∀ w, order (ref w)=order w)
    (odd : ∀ w, sign (ref w)= -sign w) (w : S) :
    predict (order w)*sign w+predict (order (ref w))*sign (ref w)=0 := by
  rw [same,odd];ring

theorem parityLaw {S O : Type} (E : (S → ℝ) → ℝ)
    (ref : S → S) (order : S → O) (sign : S → ℝ) (predict : O → ℝ)
    (same : ∀ w, order (ref w)=order w) (odd : ∀ w, sign (ref w)= -sign w)
    (inv : ∀ g, E (fun x => g (ref x))=E g)
    (lin : ∀ g, E (fun x => -g x)= -E g) :
    E (fun x => predict (order x)*sign x)=0 := by
  have h := inv (fun x => predict (order x)*sign x)
  simp only [same, odd, mul_neg] at h
  rw [lin] at h
  linarith

theorem car (a b h : ℝ) (pos : h≠0) (zero : a=0) :
    ¬ (0 ≤ a*b-h^2) := by
  rw [zero];nlinarith [sq_pos_of_ne_zero pos]

theorem additive (x y b : ℝ) (h : 0 < b) (det : b^2 ≤ x*y) (hx : x=y) :
    b ≤ |x| := by
  rw [← hx] at det
  nlinarith [sq_abs x,abs_nonneg x]

theorem momentFloor (t r v : ℝ) (h : 0≤t) (p : 2/15 ≤ r) (q : v≤19/3)
    (holder : r^3≤(2*t)^2*v) : 967/100000 < t := by
  have f : (2/15:ℝ)^3 ≤ r^3 := pow_le_pow_left₀ (by norm_num) p 3
  have j := mul_le_mul_of_nonneg_left q (sq_nonneg (2*t))
  by_contra! g
  nlinarith [mul_nonneg (show 0≤967/100000-t by linarith) (show 0≤967/100000+t by linarith)]

theorem moment2 (a b : ℝ) (h : 2*a=1+a) (g : 3*b=1+2*a+b) :
    b-a^2=1/2 := by
  have ha : a=1 := by linarith
  rw [ha];linarith

theorem rankNorm (m : ℝ) (p : 0<m) : m^4 * m^2 / (m^5*m) =1 := by
  field_simp
  ring
#print axioms noZero
#print axioms positiveIntegrand
#print axioms stieltjes
#print axioms singleCone
#print axioms energyBranches
#print axioms naiveCorners
#print axioms wilson
#print axioms parity
#print axioms parityLaw
#print axioms car
#print axioms additive
#print axioms momentFloor
#print axioms moment2
#print axioms rankNorm
end Fermion
