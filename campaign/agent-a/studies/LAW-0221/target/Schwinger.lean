import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
open Real Filter Topology
namespace Schwinger

-- y=(bs)² for a magnetic field, -(bs)² for electric. Use exact remainders.
noncomputable def S (y a : ℝ) := 1+y/6+y^2/120+y^3*a
noncomputable def C (y d : ℝ) := 1+y/2+y^2/24+y^3*d

theorem prefactor (y a : ℝ) (h : S y a ≠ 0) :
    1/S y a = 1-y/6+7*y^2/360 +
      y^3*(-7*a*y^2/360+a*y/6-a-7*y/43200-1/540)/S y a := by
  field_simp
  unfold S
  ring

theorem exponent (y a d s : ℝ) (h : S y a ≠ 0) (hs : s ≠ 0) :
    (C y d/S y a - 1)/(4*s) =
      y/(12*s) - y^2/(180*s) + y^3*(a*y^2/45-a*y/3-a+d+y/5400+1/1080)/(4*s*S y a) := by
  field_simp
  unfold C S
  ring

theorem prefLimit (a : ℝ → ℝ) (ha : ContinuousAt a 0) :
    Tendsto (fun y => (1/S y (a y)-(1-y/6+7*y^2/360))/y^2) (𝓝[≠] 0) (𝓝 0) := by
  have h0 : S 0 (a 0) ≠ 0 := by norm_num [S]
  have c : ContinuousAt (fun y => S y (a y)) 0 := by unfold S; fun_prop
  let r (y : ℝ) := y*(-7*a y*y^2/360+a y*y/6-a y-7*y/43200-1/540)/S y (a y)
  have cr : ContinuousAt r 0 := by unfold r;apply ContinuousAt.div _ c h0;fun_prop
  have l : Tendsto r (𝓝[≠] 0) (𝓝 0) := by
    have tr := cr.continuousWithinAt (s := ({0}:Set ℝ)ᶜ)
    simpa only [ContinuousWithinAt,show r 0 = 0 by simp [r]] using tr
  apply l.congr'
  filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (c.eventually_ne h0)] with y hy hs
  have hn : y ≠ 0 := hy
  have hp : S y (a y) ≠ 0 := hs
  rw [prefactor y _ hp]
  unfold r
  field_simp
  ring

theorem expLimit (a d : ℝ → ℝ) (ha : ContinuousAt a 0) (hd : ContinuousAt d 0) :
    Tendsto (fun y => (C y (d y)/S y (a y)-(1+y/3-y^2/45))/y^2) (𝓝[≠] 0) (𝓝 0) := by
  have h0 : S 0 (a 0) ≠ 0 := by norm_num [S]
  have c : ContinuousAt (fun y => S y (a y)) 0 := by unfold S; fun_prop
  let r (y : ℝ) := y*(a y*y^2/45-a y*y/3-a y+d y+y/5400+1/1080)/S y (a y)
  have cr : ContinuousAt r 0 := by unfold r;apply ContinuousAt.div _ c h0;fun_prop
  have l : Tendsto r (𝓝[≠] 0) (𝓝 0) := by
    have tr := cr.continuousWithinAt (s := ({0}:Set ℝ)ᶜ)
    simpa only [ContinuousWithinAt,show r 0 = 0 by simp [r]] using tr
  apply l.congr'
  filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (c.eventually_ne h0)] with y hy hs
  have hn : y ≠ 0 := hy
  have hp : S y (a y) ≠ 0 := hs
  have e := exponent y (a y) (d y) 1 hp (by norm_num)
  unfold r
  field_simp at e ⊢
  linarith [congrArg (fun x : ℝ => x*y) e]

theorem radial (s t z b q e : ℝ) (hs : s ≠ 0) :
    s*(-e*q-t-z/4*(b^2-e*q^2-2*q/s)) + 2*z*(-q/4) +
      s*(t+b^2*z/4-4*e*((-q/4)+z*(-q/4)^2)) = 0 := by
  field_simp
  ring

theorem gaussian (x : ℝ) :
    (cosh x-sinh x)/(cosh x+sinh x)^2 = exp (-(3*x)) := by
  rw [cosh_eq,sinh_eq,show (exp x+exp (-x))/2-(exp x-exp (-x))/2=exp (-x) by ring,
      show (exp x+exp (-x))/2+(exp x-exp (-x))/2=exp x by ring,←exp_nat_mul]
  rw [←exp_sub]
  congr 1
  push_cast
  ring

#print axioms prefactor
#print axioms exponent
#print axioms prefLimit
#print axioms expLimit
#print axioms radial
#print axioms gaussian
end Schwinger
namespace Schwinger

-- The leading coefficient is fixed by the null transport. One
-- characteristic update forces the next power independently of the tail.
noncomputable def update (e a t : ℝ) (f : ℕ → ℕ → ℝ) (i j : ℕ) :=
  (4*e*((j:ℝ)+1)^2*f i (j+1) - t*f i j -
    3*a*(if j = 0 then 0 else f i (j-1))) /
      (4*((i:ℝ)+1)*((i:ℝ)+2+2*(j:ℝ)))

theorem finiteAgreement (e a t : ℝ) (f : ℕ → ℕ → ℕ → ℝ) (g : ℕ → ℕ → ℝ)
    (one : ∀ n j, f n 0 j = g 0 j)
    (step : ∀ n i j, f (n+1) (i+1) j = update e a t (f n) i j)
    (fixed : ∀ i j, g (i+1) j = update e a t g i j)
    (i n j : ℕ) (h : i ≤ n) : f n i j = g i j := by
  induction i generalizing n j with
  | zero => exact one n j
  | succ i ih =>
    cases n with
    | zero => exact False.elim ((Nat.not_succ_le_zero i) h)
    | succ n =>
      have hn := Nat.le_of_succ_le_succ h
      rw [step, fixed]
      unfold update
      rw [ih n (j+1) hn, ih n j hn, ih n (j-1) hn]
#print axioms finiteAgreement
end Schwinger
