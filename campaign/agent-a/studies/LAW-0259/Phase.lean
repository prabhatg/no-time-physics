import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Phase
-- Cosines after rotating the two sectors by opposite half angles.
theorem coldSwap (x y c t b : ℝ) :
    b*(1-(x*c-y*t))+b*(1-(x*c+y*t))=2*b*(1-x*c) := by ring
theorem swapCost (x y c t a b : ℝ) :
    (a*(1-(x*c-y*t))+b*(1-(x*c+y*t)))-
     (a*(1-(x*c+y*t))+b*(1-(x*c-y*t)))=2*(a-b)*y*t := by ring
theorem hotSplit (y t a b : ℝ) (hy : y<0) (ht : 0<t) (h : a<b) :
    0<2*(a-b)*y*t := by
  rw [show 2*(a-b)*y*t=2*(b-a)*(-y)*t by ring]
  have hp : 0<b-a := by linarith
  have hq : 0< -y := by linarith
  positivity
theorem massBand (u w : ℝ) :
  (u-w<0 ∧ 0<u+w) ↔ (-w<u ∧ u<w) := by
  constructor <;> intro h <;> constructor <;> linarith [h.1,h.2]
theorem onlyOneWay (u w : ℝ) (hw : 0<w) (h : 0<u-w) : 0<u+w := by linarith
theorem portal (u w k : ℝ) (h : w≤u) (hk : 0≤k) : 0≤k+u-w := by linarith
theorem modeEnergy (u v m g : ℝ) :
    2*v*(m*u-g*v)-2*m*u*v= -2*g*v^2 := by ring
theorem wron (x y u v m g : ℝ) :
    x*(m*y-g*v)-y*(m*x-g*u)= -g*(x*v-y*u) := by ring
theorem positiveStep (x u h m g : ℝ) (hx : 0<x) (hu : 0≤u) (hh : 0<h)
    (hm : 0<m) (hg : h*g≤1) : 0<u+h*(m*x-g*u) := by
  have h1 := mul_nonneg (sub_nonneg.mpr hg) hu
  have h2 : 0<h*m*x := by positivity
  linarith
theorem share (b x : ℝ) (hb : 3*b≤1) (hx : 2*x≤1-b) : 3*(b+x)≤2 := by linarith
theorem dark (v d g : ℝ) (hv : 0<v) (hb : 3*v≤2)
    (hg : 0<g) (h : g*(1-v)≤d*v) : g≤2*d := by
  apply le_of_mul_le_mul_right _ hv
  nlinarith [mul_nonneg hg.le (show 0≤2-3*v by linarith)]
theorem continuousSplit (q u a b : ℝ) (h : a=b) :
    (q-4*a+u)-(q-4*b+u)=0 := by rw [h]; ring
theorem thermalThreshold (eta p : ℝ) (he : 0<eta)
    (h : p*(1+eta)=3+eta) : 1<p ∧ p<3 := by
  constructor
  · apply lt_of_mul_lt_mul_right _ (show 0≤1+eta by linarith)
    linarith
  · apply lt_of_mul_lt_mul_right _ (show 0≤1+eta by linarith)
    linarith
theorem anomalyRatio (m n k chi : ℝ) (hk : 0<k) (h : m*k=2*chi) (j : n*k=chi) :
    m=2*n := by
  apply mul_right_cancel₀ hk.ne'
  linarith
theorem freeScale (m k c t : ℝ) (h : m*k=c) : (m*t)*(k*t)=c*t^2 := by rw [←h];ring
theorem changeKinetic (m k n c : ℝ) (hk : 0<k) (h : m*k=c) (j : n*(4*k)=c) :
    m=4*n := by
  apply mul_right_cancel₀ hk.ne'
  linarith
theorem temperatureScale (a b t : ℝ) (h : a=b) : a*t^4=b*t^4 := by rw [h]
theorem degeneracy (T L a b x y : ℝ) :
    (T*a)*(L*b)*(x*y)=(T*L)*(a*x)*(b*y) := by ring
end Phase
#print axioms Phase.coldSwap
#print axioms Phase.swapCost
#print axioms Phase.hotSplit
#print axioms Phase.massBand
#print axioms Phase.onlyOneWay
#print axioms Phase.portal
#print axioms Phase.modeEnergy
#print axioms Phase.wron
#print axioms Phase.positiveStep
#print axioms Phase.share
#print axioms Phase.dark
#print axioms Phase.continuousSplit
#print axioms Phase.thermalThreshold
#print axioms Phase.anomalyRatio
#print axioms Phase.freeScale
#print axioms Phase.changeKinetic
#print axioms Phase.temperatureScale
#print axioms Phase.degeneracy

namespace Phase
theorem dissipated (w u j q : ℝ) :
    w*(-q*(w+j*u))+u*(-q*j*(w+j*u))= -q*(w+j*u)^2 := by ring
theorem dampPower (q w u j : ℝ) (h : 0≤q) :
    w*(-q*(w+j*u))+u*(-q*j*(w+j*u)) ≤ 0 := by
  rw [dissipated]
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr h) (sq_nonneg _)
theorem torqueFlip (q t g : ℝ) (h : g<q*t) : 0 < -g+q*t ∧ g-q*t < 0 := by
  constructor <;> linarith
theorem movingAngle (x y u v : ℝ) (hx : 0<x) (hy : 0<y) (hu : 0≤u) (hv : v<0) :
    0<y*u-x*v := sub_pos.mpr (lt_of_lt_of_le (mul_neg_of_pos_of_neg hx hv) (mul_nonneg hy.le hu))
end Phase
#print axioms Phase.dissipated
#print axioms Phase.dampPower
#print axioms Phase.torqueFlip
#print axioms Phase.movingAngle
