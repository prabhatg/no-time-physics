import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Reset
theorem pairLaw (r a b : ℝ) :
   (r^2*(1+a)*(1+b) + r*(1-r)*(1+a) + r*(1-r)*(1+b) + (1-r)^2) =
   (1+r*a)*(1+r*b) := by ring

theorem maskCost (n q k b f : ℝ) (hn : n=q) (hf : f*q=k)
    (hb : 3*b+k<n) : 3*b+f*n<n := by
    rw [hn,hf]
    linarith

theorem parity (r a b c : ℝ) (hr : 0<r) (h : a*b*c=1) :
    r*a*b*c>0 := by
    have h1 : r*a*b*c=r*(a*b*c) := by ring
    rw [h1,h]
    linarith

theorem singleton (n x : ℝ) (h : (1+n)^2*x ≤ 1+n)
    (hn : n>0) : (1+n)*x ≤ 1 := by
    by_contra! bad
    nlinarith [mul_lt_mul_of_pos_left bad (show 0<1+n by linarith)]

theorem bathFloor (q t delta info div : ℝ) (ht : t>0) (hi : 0≤info) (hd : 0≤div)
    (h : q=t*(delta+info+div)) : t*delta ≤ q := by
    rw [h]
    exact mul_le_mul_of_nonneg_left (by linarith) ht.le

theorem noCycle (budget rate n : ℝ) (hr : rate>0)
    (hn : n>0) (h : budget+n*rate ≤ budget) : False := by
    linarith [mul_pos hn hr]
#print axioms pairLaw
#print axioms maskCost
#print axioms parity
#print axioms singleton
#print axioms bathFloor
#print axioms noCycle
end Reset
