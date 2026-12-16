import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

open Real Set
noncomputable section
namespace Diamond
def J (x : ℝ) := log (1+x) - x/(1+x)
def gap (x : ℝ) := x^2/(2*(1+x)) - J x
def h (x : ℝ) := x^2/((1+x)^2 * J x)
theorem jprime (x : ℝ) (p : 0≤x) : HasDerivAt J (x/(1+x)^2) x := by
  have a := (hasDerivAt_id' x).const_add 1
  have e : 1+x ≠ 0 := by positivity
  unfold J
  convert (a.log e).sub ((hasDerivAt_id' x).div a e) using 1
  field_simp
  ring

theorem gprime (x : ℝ) (p : 0≤x) : HasDerivAt gap (x^2/(2*(1+x)^2)) x := by
  have a := ((hasDerivAt_id' x).const_add 1).const_mul 2
  unfold gap
  convert (((hasDerivAt_id' x).pow 2).div a (by positivity)).sub (jprime x p) using 1
  field_simp
  ring

theorem jmono : StrictMonoOn J (Ici 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ici _)
    (fun x hx => (jprime x hx).continuousAt.continuousWithinAt)
  rw [interior_Ici]
  intro x hx
  have p : 0<x := hx
  rw [(jprime x p.le).deriv]
  positivity

theorem gmono : StrictMonoOn gap (Ici 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ici _)
    (fun x hx => (gprime x hx).continuousAt.continuousWithinAt)
  rw [interior_Ici]
  intro x hx
  have p : 0<x := hx
  rw [(gprime x p.le).deriv]
  positivity

theorem jpos {x : ℝ} (p : 0<x) : 0 < J x := by
  have u := jmono (left_mem_Ici) (mem_Ici.mpr p.le) p
  simpa [show J 0 = 0 by simp [J]] using u

theorem gpos {x : ℝ} (p : 0<x) : 0 < gap x := by
  have u := gmono (left_mem_Ici) (mem_Ici.mpr p.le) p
  simpa [show gap 0 = 0 by simp [gap,J]] using u

theorem hprime (x : ℝ) (p : 0<x) :
    HasDerivAt h (-(2*x*gap x/((1+x)^3*(J x)^2))) x := by
  have q := jpos p
  have a := (((hasDerivAt_id' x).const_add 1).pow 2).mul (jprime x p.le)
  unfold h gap
  convert ((hasDerivAt_id' x).pow 2).div a (by positivity) using 1
  field_simp
  ring

theorem hanti : StrictAntiOn h (Ioi 0) := by
  apply strictAntiOn_of_deriv_neg (convex_Ioi _)
    (fun x hx => (hprime x hx).continuousAt.continuousWithinAt)
  intro x hx
  have p : 0<x := interior_subset hx
  have q := jpos p
  have g := gpos p
  rw [(hprime x p).deriv]
  exact neg_neg_of_pos (by positivity)

theorem rprime (w x : ℝ) (p : 0<x) (q : 0<w) :
    HasDerivAt (fun t => J (t*w)/J t) (J (x*w)/(x*J x)*(h (x*w)-h x)) x := by
  have a := jpos p
  have b := jpos (mul_pos p q)
  have r := (jprime (x*w) (mul_pos p q).le).comp x ((hasDerivAt_id' x).mul_const w)
  unfold h
  convert r.div (jprime x p.le) a.ne' using 1
  field_simp
  ring

theorem ratio (w : ℝ) (q : 0<w) (u : w<1) :
    StrictMonoOn (fun t => J (t*w)/J t) (Ioi 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ioi _)
    (fun x hx => (rprime w x hx q).continuousAt.continuousWithinAt)
  intro x hx
  have p : 0<x := interior_subset hx
  have a := jpos p
  have b := jpos (mul_pos p q)
  rw [(rprime w x p q).deriv]
  exact mul_pos (by positivity) (sub_pos.mpr
    (hanti (mem_Ioi.mpr (mul_pos p q)) (mem_Ioi.mpr p) (mul_lt_of_lt_one_right p u)))

#print axioms jmono
#print axioms gmono
#print axioms hanti
#print axioms ratio
end Diamond

namespace Diamond
open MeasureTheory
-- A common coupling of U and W, with x_i = J⁻¹(U J(a_i)).
theorem link_fraction {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]
    (u w x y : Ω → ℝ) (n a b : ℝ) (pn : 0<n) (pa : 0<a) (ab : a<b)
    (pu : ∀ i, 0<u i) (pw : ∀ i, 0<w i) (qw : ∀ i, w i<1)
    (px : ∀ i, 0<x i) (py : ∀ i, 0<y i)
    (ex : ∀ i, J (x i)=u i*J a) (ey : ∀ i, J (y i)=u i*J b)
    (f g : Ω → ℝ)
    (ef : ∀ i, f i=exp (-(n*u i)*(J (x i*w i)/J (x i))))
    (eg : ∀ i, g i=exp (-(n*u i)*(J (y i*w i)/J (y i))))
    (fi : Integrable f μ) (gi : Integrable g μ) :
    (∫ i, g i ∂μ) < ∫ i, f i ∂μ := by
  have e (i : Ω) : 0 < (f-g) i := by
    have l : J (x i) < J (y i) := by
      rw [ex,ey]
      exact mul_lt_mul_of_pos_left (jmono (mem_Ici.mpr pa.le) (mem_Ici.mpr (pa.trans ab).le) ab) (pu i)
    have k : x i < y i := by
      by_contra! h
      exact (not_lt_of_ge (jmono.monotoneOn (mem_Ici.mpr (py i).le)
        (mem_Ici.mpr (px i).le) h)) l
    rw [Pi.sub_apply,ef,eg,sub_pos,exp_lt_exp]
    exact mul_lt_mul_of_neg_left (ratio _ (pw i) (qw i) (mem_Ioi.mpr (px i))
      (mem_Ioi.mpr (py i)) k) (neg_neg_of_pos (mul_pos pn (pu i)))
  have full : Function.support (f-g)=Set.univ :=
    Set.eq_univ_of_forall (fun i => (e i).ne')
  have p := (integral_pos_iff_support_of_nonneg (fun i => (e i).le) (fi.sub gi)).mpr
    (by rw [full,measure_univ]; exact zero_lt_one)
  change 0 < ∫ i, f i - g i ∂μ at p
  rw [integral_sub fi gi] at p
  exact sub_pos.mp p
#print axioms link_fraction
end Diamond
