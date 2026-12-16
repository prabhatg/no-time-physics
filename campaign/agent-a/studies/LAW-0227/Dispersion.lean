import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
open Filter Real Set
open scoped Topology
noncomputable section
namespace Dispersion

def F (x z s : ℝ) := -(x+z)*log (1+z/s)+x*z/s
def density (x z s : ℝ) := z^2*(s-x)/(s^2*(s+z))

theorem primitive (x z s : ℝ) (hs : 0<s) (hz : 0≤z) :
    HasDerivAt (F x z) (density x z s) s := by
  have h : 0<1+z/s := by positivity
  have h1 := ((hasDerivAt_const s z).div (hasDerivAt_id' s) hs.ne').const_add 1
  have h2 := ((h1.log h.ne').const_mul (-(x+z))).add ((hasDerivAt_const s (x*z)).div (hasDerivAt_id' s) hs.ne')
  have h3 : 0<s+z := by positivity
  convert h2 using 1
  unfold density
  field_simp
  ring

theorem finite (x z y : ℝ) (hx : 0<x) (hz : 0≤z) (hy : x≤y) :
    (∫ s in x..y, density x z s)=F x z y-F x z x := by
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt
  · intro s hs
    rw [uIcc_of_le hy] at hs
    exact primitive x z s (lt_of_lt_of_le hx hs.1) hz
  · apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hy]
    intro s hs
    have h : 0<s := hx.trans_le hs.1
    unfold density
    apply ContinuousAt.continuousWithinAt
    fun_prop (disch := positivity)

theorem dispersion (x z : ℝ) (hx : 0<x) (hz : 0≤z) :
    Tendsto (fun y => ∫ s in x..y, density x z s) atTop
      (𝓝 ((x+z)*log (1+z/x)-z)) := by
  have g : Tendsto (fun y : ℝ => 1+z/y) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds (x := (1:ℝ))).add
      ((tendsto_const_nhds (x := z)).div_atTop (tendsto_id : Tendsto (fun y : ℝ => y) atTop atTop))
  have h : Tendsto (F x z) atTop (𝓝 0) := by
    have a := (Real.continuousAt_log (by norm_num : (1:ℝ)≠0)).tendsto.comp g
    have b : Tendsto (fun y : ℝ => x*z/y) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
    unfold F
    simpa [Function.comp_def] using (a.const_mul (-(x+z))).add b
  have hd := h.sub_const (F x z x)
  rw [show 0-F x z x=(x+z)*log (1+z/x)-z by unfold F; field_simp; ring] at hd
  apply hd.congr'
  filter_upwards [eventually_ge_atTop x] with y hy
  exact (finite x z y hx hz hy).symm

theorem positive (x z s : ℝ) (hx : 0<x) (hs : x≤s) (hz : 0≤z) : 0≤density x z s := by
  have : 0<s := hx.trans_le hs
  have : 0≤s-x := by linarith
  unfold density
  positivity

#print axioms primitive
#print axioms finite
#print axioms dispersion
#print axioms positive
end Dispersion
