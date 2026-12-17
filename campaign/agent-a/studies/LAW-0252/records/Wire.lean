import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace Wire

theorem pairSum (x y z a : ℝ)
    (xy : x+y ≤ a) (yz : y+z ≤ a) (zx : z+x ≤ a) :
    2*(x+y+z) ≤ 3*a := by linarith

theorem average (x y z a p h : ℝ)
    (pairs : 2*(x+y+z) ≤ 3*a) (blank : (x+y+z)/3 ≥ p*(1-h)) :
    2*p*(1-h) ≤ a := by linarith

theorem entropyCap (before after transcript conditional cap : ℝ)
    (a : before = 0) (b : 0 ≤ conditional)
    (c : after = before + transcript - conditional) (d : transcript ≤ cap) :
    after ≤ cap := by linarith

theorem geometric (x t a b : ℝ) (m : x ≤ t) (rate : 0 ≤ b) :
    a + x*b ≤ a + t*b := by
  linarith [mul_le_mul_of_nonneg_right m rate]

theorem errorIdentity (p r l : ℝ) (hp : p=r+l) :
    p - (r-l) = 2*l := by linarith

theorem noisy (p h p0 h0 : ℝ)
    (a : 0 ≤ p0) (b : p0 ≤ p) (c : h ≤ h0) (d : h0 ≤ 1) :
    p0*(1-h0) ≤ p*(1-h) := by
  have hp : 0 ≤ p := by linarith
  linarith [mul_le_mul_of_nonneg_left c hp,mul_le_mul_of_nonneg_right b (sub_nonneg.mpr d)]

theorem intercept (x y a b : ℝ) (h1 : x+a=y+b) (h3 : 3*x+a=3*y+b) :
    x=y ∧ a=b := by constructor <;> linarith

theorem delay (p x y a b : ℝ) :
    ((a+3*p*x)-(a+p*x))*y = ((b+3*p*y)-(b+p*y))*x := by ring

theorem drift (x a b y : ℝ) :
    x+y*a=(x+y*(a-b))+y*b := by ring

theorem timing (e g c r : ℝ) (h : c=(1-e)*r+e*g)
    (he : 0 ≤ e) (hg : g ≤ 1) :
    c-e ≤ (1-e)*r := by
  linarith [mul_le_mul_of_nonneg_left hg he]

theorem secret (a b e : ℝ) (h : 0 ≤ e) (hb : a ≤ b) :
    a-e*b ≤ a-e*a := by
  linarith [mul_le_mul_of_nonneg_left hb h]

theorem failure (a b : ℝ) (h : 7639/1000 < a) (k : b ≤ 7487/1000) :
    b < a := by linarith
#print axioms pairSum
#print axioms average
#print axioms entropyCap
#print axioms geometric
#print axioms errorIdentity
#print axioms noisy
#print axioms intercept
#print axioms delay
#print axioms drift
#print axioms timing
#print axioms secret
#print axioms failure
end Wire
