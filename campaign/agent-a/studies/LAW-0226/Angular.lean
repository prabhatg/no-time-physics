import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Real MeasureTheory Set Finset
noncomputable section
namespace Angular

theorem chord (x y : ℝ) (h : 0≤x) (q : x≤y) (r : y≤π) (p : 0<y) :
    (x/y)*sin y ≤ sin x := by
  have a := strictConcaveOn_sin_Icc.concaveOn.2
    (show y ∈ Icc (0:ℝ) π from ⟨p.le,r⟩) (show (0:ℝ) ∈ Icc (0:ℝ) π from ⟨le_rfl,pi_pos.le⟩)
    (div_nonneg h p.le) (sub_nonneg.mpr ((div_le_one p).mpr q))
    (show x/y+(1-x/y)=1 by ring)
  simpa [smul_eq_mul,div_mul_cancel₀ _ p.ne'] using a

theorem upper (a t : ℝ) (p : 0<a) (b : a≤π/2) (h : a≤t) :
    sin t ≤ sin a/a*t := by
  have r : 0<t := lt_of_lt_of_le p h
  by_cases l : t≤π
  · have e := chord a t p.le h l r
    rw [div_mul_eq_mul_div, div_le_iff₀ r] at e
    rw [div_mul_eq_mul_div, le_div_iff₀ p]
    nlinarith
  · have f := Real.mul_le_sin p.le b
    have q : 0<π := Real.pi_pos
    rw [div_mul_eq_mul_div, div_le_iff₀ q] at f
    have g : a ≤ sin a*t := by nlinarith [mul_nonneg (Real.sin_nonneg_of_nonneg_of_le_pi p.le (by linarith)) (show 0≤t-π by linarith)]
    rw [div_mul_eq_mul_div, le_div_iff₀ p]
    nlinarith [mul_le_mul_of_nonneg_right (Real.sin_le_one t) p.le]

theorem tangent (a x : ℝ) (p : 0<a) (b : a≤π/2) :
    cos a - (sin a/a)*((x^2-a^2)/2) ≤ cos x := by
  rw [←sq_abs x,←Real.cos_abs x]
  rcases le_total a |x| with h|h
  · have e := intervalIntegral.integral_mono_on (f:=Real.sin) (g:=fun u => sin a/a*u)
      (μ:=volume) h (Real.continuous_sin.intervalIntegrable _ _)
      ((continuous_const.mul continuous_id').intervalIntegrable _ _)
      (fun t ht => upper a t p b ht.1)
    rw [integral_sin,intervalIntegral.integral_const_mul,integral_id] at e
    linarith
  · have e := intervalIntegral.integral_mono_on (g:=Real.sin) (f:=fun u => sin a/a*u)
      (μ:=volume) h ((continuous_const.mul continuous_id').intervalIntegrable _ _)
      (Real.continuous_sin.intervalIntegrable _ _)
      (fun t ht => by
        change sin a/a*t ≤ sin t
        rw [show sin a/a*t=t/a*sin a by ring]
        exact chord t a (le_trans (abs_nonneg x) ht.1) ht.2 (by linarith) p)
    rw [integral_sin,intervalIntegral.integral_const_mul,integral_id] at e
    linarith

theorem cosine {ι : Type} (I : Finset ι) (w t : ι → ℝ) (a : ℝ)
    (p : 0<a) (b : a≤π/2) (q : ∀ i ∈ I, 0≤w i) (s : ∑ i ∈ I, w i=1)
    (h : ∑ i ∈ I, w i*(t i)^2 ≤ a^2) :
    cos a ≤ ∑ i ∈ I, w i*cos (t i) := by
  have u : 0≤sin a/a/2 := by
    have ss := Real.sin_nonneg_of_nonneg_of_le_pi p.le (show a≤π by linarith)
    positivity
  calc
    cos a ≤ cos a - (sin a/a/2)*((∑ i ∈ I, w i*(t i)^2)-a^2) :=
      (le_sub_self_iff _).mpr (mul_nonpos_of_nonneg_of_nonpos u (sub_nonpos.mpr h))
    _ = ∑ i ∈ I, (w i*cos a - sin a/a/2*(w i*(t i)^2-w i*a^2)) := by
      rw [sum_sub_distrib,←mul_sum,sum_sub_distrib,←sum_mul,←sum_mul,s]
      ring
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      nlinarith [mul_le_mul_of_nonneg_left (tangent a (t i) p b) (q i hi)]

theorem centering (m v L : ℝ) (a : 0≤m) (b : m≤L) :
    v+(m-L/2)^2 ≤ v+(L/2)^2 := by nlinarith

theorem spill (eps r l : ℝ) (a : |r|≤eps) (b : l≤eps^2/2) :
    l+r^2/2 ≤ eps^2 := by nlinarith [abs_le.mp a, sq_abs r]

theorem correction (x y u v e s : ℝ) (h : |x-u| ≤ 2*e^2)
    (j : |y-v| ≤ 2*e^2) (k : |u-v|≤2*s) :
    |(x-y)/2| ≤ s+2*e^2 := by
  have a := abs_le.mp h
  have b := abs_le.mp j
  have c := abs_le.mp k
  apply abs_le.mpr
  constructor <;> linarith

theorem form (M A K : ℝ) (p : 0<M) :
    ((K+A)^2-K^2)/(2*M)=A*K/M+A^2/(2*M) := by field_simp; ring

theorem recoil (u v g : ℝ) : (u-g)+(v+g)=u+v := by ring

theorem work (a b K J : ℝ) : (a+K)+(b+J-K)=a+b+J := by ring

theorem kinetic (w p n : ℝ) (a : 0<w) (b : 0<p) :
    n^2*(20/(3*w^2))/(2*p)/p ≤ 1/100 ↔ 1000*n^2 ≤ 3*(w*p)^2 := by
  rw [div_le_iff₀ b,div_le_iff₀ (show 0<2*p by positivity),←mul_div_assoc,div_le_iff₀ (show 0<3*w^2 by positivity)]
  constructor <;> intro h <;> nlinarith

theorem separation (signal bound e observed : ℝ) (a : |observed-signal| ≤ e)
    (b : bound+2*e < signal) : bound < observed-e := by
  linarith [(abs_le.mp a).1]
#print axioms chord
#print axioms upper
#print axioms tangent
#print axioms cosine
#print axioms centering
#print axioms spill
#print axioms correction
#print axioms form
#print axioms recoil
#print axioms work
#print axioms kinetic
#print axioms separation
end Angular
namespace Followup
theorem offset (z x y b : ℝ) (h : z=(1-b)*x+b*y) :
    z-x=b*(y-x) := by rw [h]; ring

theorem common (z x y b : ℝ) (h : z=(1-b)*x+b*y) (hb : 0<b) (hz : z=x) :
    y=x := by
  have a := offset z x y b h
  rw [hz,sub_self] at a
  exact sub_eq_zero.mp ((mul_eq_zero.mp a.symm).resolve_left hb.ne')

theorem capA {ι : Type} (I : Finset ι) (w t : ι → ℝ) (a S D re e : ℝ)
    (p : 0<a) (b : a≤π/2) (q : ∀ i ∈ I, 0≤w i) (s : ∑ i ∈ I, w i=1)
    (h : ∑ i ∈ I, w i*(t i)^2 ≤ a^2) (r : re=∑ i ∈ I, w i*cos (t i))
    (u : D^2+re^2≤1) (v : |S|≤D+2*e) : |S|≤sin a+2*e := by
  have j : cos a ≤ re := r.symm ▸ Angular.cosine I w t a p b q s h
  have l : 0≤cos a := cos_nonneg_of_mem_Icc ⟨by linarith,b⟩
  have m : 0≤sin a := sin_nonneg_of_nonneg_of_le_pi p.le (by linarith)
  have n : D≤sin a := by nlinarith [sin_sq_add_cos_sq a, mul_nonneg (sub_nonneg.mpr j) (show 0≤re+cos a by linarith)]
  linarith

theorem apparatus (S x y u v c e r : ℝ) (k : |u-v| ≤ 2*sin c)
    (h : |x-u| ≤ 2*e^2) (j : |y-v| ≤ 2*e^2)
    (w : |S-(x-y)/2| ≤ 2*r) : |S|≤sin c+2*e^2+2*r := by
  have a := abs_le.mp (Angular.correction x y u v e (sin c) h j k)
  have b := abs_le.mp w
  apply abs_le.mpr
  constructor <;> linarith

#print axioms offset
#print axioms common
#print axioms capA
#print axioms apparatus
end Followup
