import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.MeasureTheory.Integral.Lebesgue.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
open Real MeasureTheory Set
open scoped ENNReal
namespace Tile

theorem annulus (A u r : ℝ) (hA : 0<A) (hu : 0<u) :
    1 ≤ A*(u*r+1/u)/4 ∧ A*(u*r+1/u)/4 ≤ 2 ↔
    (4/A-1/u)/u ≤ r ∧ r ≤ (8/A-1/u)/u := by
  rw [div_le_iff₀ hu, le_div_iff₀ hu, sub_le_iff_le_add, le_sub_iff_add_le,
      div_le_iff₀ hA, le_div_iff₀ hA]
  constructor <;> rintro ⟨h,k⟩ <;> constructor <;> nlinarith

theorem lower (A u : ℝ) (h : 0<A) (g : A≤1) (hu : 1≤u) :
    0 ≤ (4/A-1/u)/u := by
  have p : 0<u := by linarith
  apply div_nonneg _ p.le
  rw [sub_nonneg,div_le_div_iff₀ p h]
  linarith

noncomputable def mass (c A : ℝ) :=
  ∫ u in (1:ℝ)..2, (2*π*c*u)*(π*((8/A-1/u)/u-(4/A-1/u)/u))
theorem orbit (c A : ℝ) (h : 0<A) : mass c A = 8*π^2*c/A := by
  have f : Set.EqOn (fun u => (2*π*c*u)*(π*((8/A-1/u)/u-(4/A-1/u)/u)))
      (fun _ => 8*π^2*c/A) (uIcc (1:ℝ) 2) := by
    intro u hu
    rw [uIcc_of_le (by norm_num : (1:ℝ)≤2)] at hu
    have hu' : 0<u := by linarith [hu.1]
    dsimp
    field_simp
    ring
  unfold mass
  rw [intervalIntegral.integral_congr f, intervalIntegral.integral_const]
  simp
  ring

theorem relation (ν : Measure ℝ) (I : Set ℝ)
    (hi : MeasurableSet I) (hI : I ⊆ Ioc 0 1) (c : ℝ) (hc : 0≤c) :
    (∫⁻ A in I, ENNReal.ofReal (mass c A) ∂ν) =
    ENNReal.ofReal (8*π^2*c) * ∫⁻ A in I, ENNReal.ofReal (1/A) ∂ν := by
  have hm : Measurable (fun A : ℝ => ENNReal.ofReal (1/A)) := by fun_prop
  rw [←lintegral_const_mul _ hm]
  apply lintegral_congr_ae
  filter_upwards [ae_restrict_mem hi] with A hmem
  have hA := hI hmem
  rw [orbit _ _ hA.1, ← ENNReal.ofReal_mul (by positivity : 0≤8*π^2*c)]
  congr 1
  ring

theorem diagonal (p m j s : ℤ) (hj : j=1+p*s)
    (v : ℤ) (h : 2*j*(p^2*m)+p^2*v=0) (hp : 0<p) :
    2*m*p ∣ v+2*m := by
  use -s
  have a : p^2*(v+2*m - 2*m*p*(-s))=0 := by rw [hj] at h; linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp a).resolve_left (by positivity : p^2 ≠ 0))
theorem norm (p m t w : ℤ) (hp : 0<p)
    (h : 2+2*p*t+p^2*w=2) (q : t=p*m) : w= -2*m := by
  have a : p^2*(w-(-2*m))=0 := by rw [q] at h; linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp a).resolve_left (by positivity : p^2 ≠ 0))

theorem three (a b c d : ℤ) :
    2*(a-b-c)^2+(b-c)^2+2*d^2 =
    (2*a-b-c)^2-2*(a^2-b^2-c^2-d^2) := by ring

#print axioms annulus
#print axioms lower
#print axioms orbit
#print axioms relation
#print axioms diagonal
#print axioms norm
#print axioms three
end Tile

namespace Tile
-- X, Y norm 2. E is lab X-energy, L the X-Y dot product.
-- Lab Y-energy is (E L - R S c)/2, with c the angle cosine.
theorem cap (E L R S c K : ℝ) (he : 2≤E) (hl : 3≤L)
    (hr : E/2≤R) (hs : L/2≤S) (r : R≤E) (s : S≤L)
    (hc : c≤1) (lab : (E*L-R*S*c)/2≤K) : 1-c ≤ 8*K/(E*L) := by
  have hp : 0<E*L := by positivity
  rw [le_div_iff₀ hp]
  have a := mul_le_mul hr hs (by linarith) (by linarith)
  have d := mul_le_mul r s (by linarith) (by linarith)
  nlinarith [mul_le_mul_of_nonneg_right a (sub_nonneg.mpr hc)]

theorem ceiling (E F L R S c : ℝ) (he : 0 ≤ E) (_hf : 0 ≤ F)
    (hr : 0 ≤ R) (hs : 0 ≤ S) (r : R ≤ E) (s : S ≤ F)
    (hc : -1 ≤ c) (lab : L = E*F-R*S*c) : L ≤ 2*E*F := by
  nlinarith [mul_le_mul r s hs he, mul_nonneg (mul_nonneg hr hs) (show 0 ≤ c+1 by linarith)]

-- Integer heights of a second lift in a residue class.
theorem liftHeight (H b t j k p m : ℝ) (hb : 1 ≤ b) (hp : 0<p)
    (hm : 0≤m) (hj : H≤b*(j-t)) (hk : b*(k-t)≤2*H)
    (hjk : k-j=p*m) : m ≤ H/p := by
  rw [le_div_iff₀ hp]
  nlinarith [mul_le_mul_of_nonneg_right hb (mul_nonneg hp.le hm),
    congrArg (fun x => b*x) hjk]
#print axioms cap
#print axioms ceiling
#print axioms liftHeight
end Tile
