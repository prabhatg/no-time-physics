import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Real MeasureTheory Set
noncomputable section
namespace Transport

-- Opposite signs in a one-parameter symmetric positive family.
theorem matched (l r : ℝ → ℝ) (a b : ℝ) (ab : a ≤ b)
    (p : ContinuousOn l (Icc a b)) (q : ContinuousOn r (Icc a b))
    (ha : r a ≤ l a) (hb : l b ≤ r b) :
    ∃ s ∈ Icc a b, l s = r s := by
  obtain ⟨s,hs,e⟩ := intermediate_value_Icc ab (q.sub p)
    (show (0:ℝ) ∈ Icc _ _ from ⟨sub_nonpos.mpr ha,sub_nonneg.mpr hb⟩)
  exact ⟨s,hs,(sub_eq_zero.mp e).symm⟩

-- No common scalar correction for the two certified members.
theorem conflict (x y c : ℝ) (h : x^2=5*y^2)
    (a : |c*x-1| ≤ 1/100) (b : |c*y-1| ≤ 1/100) : False := by
  have p := (abs_le.mp a).2
  have q := (abs_le.mp b).1
  have g := congrArg (fun t : ℝ => t*c^2) h
  dsimp at g
  nlinarith [mul_nonneg (show 0≤101/100-c*x by linarith) (show 0≤101/100+c*x by linarith [(abs_le.mp a).1]),
    mul_nonneg (show 0≤c*y-99/100 by linarith) (show 0≤c*y+99/100 by linarith)]

-- The angular tail polynomial, averaged conditional on u=√F.
theorem angular (t u : ℝ)  :
    (∫ z in t/u..1, 2*(1-z)) = (1-t/u)^2 := by
  rw [intervalIntegral.integral_const_mul,intervalIntegral.integral_sub (g := fun x : ℝ => x)
    (intervalIntegrable_const) (continuous_id.intervalIntegrable _ _),
    intervalIntegral.integral_const,integral_id,smul_eq_mul]
  ring

-- T(t)=∫_t^1 (1-t/u)^2 dG(u²). Three upper integrals A,B,C.
theorem tail (t f : ℝ) (ht : 0<t) (A B C : ℝ → ℝ)
    (a : HasDerivAt A (-f) t) (b : HasDerivAt B (-f/t) t)
    (c : HasDerivAt C (-f/t^2) t) :
    HasDerivAt (fun x => A x-2*x*B x+x^2*C x) (-2*B t+2*t*C t) t ∧
    HasDerivAt (fun x => -2*B x+2*x*C x) (2*C t) t ∧
    A t = A t-2*t*B t+t^2*C t-t*(-2*B t+2*t*C t)+t^2/2*(2*C t) := by
  have d := hasDerivAt_id' t
  refine ⟨?_,?_,by ring⟩
  · convert (a.sub ((d.const_mul 2).mul b)).add ((d.pow 2).mul c) using 1
    field_simp
    ring
  · convert (b.const_mul (-2)).add ((d.const_mul 2).mul c) using 1
    field_simp
    ring

-- x maps the observed u to the longitudinal coordinate.
def residual (x u : ℝ) := log x-log (1-x)-(log u-log (1-u))
theorem derivative (x : ℝ → ℝ) (u P v : ℝ) (p : 0<u) (q : u<1)
    (a : 0<x u) (b : x u<1) (h : 0<1+u*(1-u)*P)
    (d : HasDerivAt x v u)
    (ode : v*(u*(1-u)*(1+u*(1-u)*P))=x u*(1-x u)) :
    HasDerivAt (fun t => residual (x t) t) (-P/(1+u*(1-u)*P)) u := by
  have mx := sub_pos.mpr b
  have mu := sub_pos.mpr q
  have e := hasDerivAt_id' u
  have hv : v=x u*(1-x u)/(u*(1-u)*(1+u*(1-u)*P)) :=
    (eq_div_iff (by positivity)).mpr ode
  convert ((d.log a.ne').sub ((d.const_sub 1).log mx.ne')).sub
    ((e.log p.ne').sub ((e.const_sub 1).log mu.ne')) using 1
  rw [hv]
  field_simp
  ring

theorem recover (x P : ℝ → ℝ) (a b : ℝ) (pa : 0<a) (pb : b<1) (ab : a≤b)
    (good : ∀ u ∈ Icc a b, 0<x u ∧ x u<1 ∧ 0<1+u*(1-u)*P u ∧
      ∃ v, HasDerivAt x v u ∧ v*(u*(1-u)*(1+u*(1-u)*P u))=x u*(1-x u))
    (reg : IntervalIntegrable (fun u => -P u/(1+u*(1-u)*P u)) volume a b) :
    (∫ u in a..b, -P u/(1+u*(1-u)*P u)) = residual (x b) b-residual (x a) a := by
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t => residual (x t) t) _ reg
  intro u hu
  rw [Set.uIcc_of_le ab] at hu
  obtain ⟨h,k,l,v,d,e⟩ := good u hu
  exact derivative x u _ v (pa.trans_le hu.1) (hu.2.trans_lt pb) h k l d e

-- Constant-rank step for a calibration-preserving path. Directions are
-- the tangent to the path. Each row of the differential is in the pivot span.
theorem locked {ι : Type*} [Fintype ι] (M : ℝ) (h : 0 < M)
    (z : ℝ → ℝ) (reg : ContinuousOn z (Icc 0 M))
    (p : ∀ t ∈ Ioo 0 M, ∃ a b : ι → ℝ, (∀ i, b i=0) ∧
      HasDerivAt z (∑ i, a i * b i) t) : z M=z 0 := by
  have g (t : ℝ) (ht : t ∈ Ioo 0 M) : HasDerivAt z 0 t := by
    obtain ⟨a,b,e,d⟩ := p t ht
    simpa [e] using d
  obtain ⟨c,_,e⟩ := exists_hasDerivAt_eq_slope z (fun _ => 0) h reg g
  exact sub_eq_zero.mp ((div_eq_zero_iff.mp e.symm).resolve_right (sub_ne_zero.mpr h.ne'))

#print axioms matched
#print axioms conflict
#print axioms angular
#print axioms tail
#print axioms derivative
#print axioms recover
#print axioms locked
end Transport
