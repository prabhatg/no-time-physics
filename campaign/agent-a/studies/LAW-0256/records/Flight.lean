import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
namespace Flight

def arrival (offset n speedInverse length wait : ℝ) : ℝ :=
  offset + n*(speedInverse*length + wait)

theorem twoSpeeds (a b n m x y l w : ℝ) :
  (arrival a n x l w-arrival a m x l w) -
  (arrival b n y l w-arrival b m y l w)=(n-m)*(x-y)*l := by
  unfold arrival
  ring

theorem twoDirections (a b n m x y l w bias : ℝ) :
  (arrival a n x l (w+bias)-arrival a m x l (w+bias)) -
  (arrival b n y l (w+bias)-arrival b m y l (w+bias))=
  (arrival a n x l (w-bias)-arrival a m x l (w-bias)) -
  (arrival b n y l (w-bias)-arrival b m y l (w-bias)) := by
  unfold arrival
  ring

theorem errorSum (a b c d e : ℝ)
  (ha : -e ≤ a ∧ a ≤ e) (hb : -e ≤ b ∧ b ≤ e)
  (hc : -e ≤ c ∧ c ≤ e) (hd : -e ≤ d ∧ d ≤ e) :
  -4*e ≤ a-b-c+d ∧ a-b-c+d ≤ 4*e := by
  obtain ⟨_,_⟩ := ha
  obtain ⟨_,_⟩ := hb
  obtain ⟨_,_⟩ := hc
  obtain ⟨_,_⟩ := hd
  constructor <;> linarith

theorem accuracy (L R f e : ℝ) (eq : 128*R=128*L*(1+f)+e)
    (lo : 0 ≤ L) (hi : L ≤ 1.005)
    (f1 : -0.0002 ≤ f) (f2 : f ≤ 0.0002)
    (e1 : -0.02 ≤ e) (e2 : e ≤ 0.02) :
    -0.00035725 ≤ R-L ∧ R-L ≤ 0.00035725 := by
  constructor
  · nlinarith [mul_nonneg lo (sub_nonneg.mpr f1)]
  · nlinarith [mul_nonneg lo (sub_nonneg.mpr f2)]

theorem distinguish (x y u v : ℝ) (gap : x+0.001 ≤ y)
    (hx : u-x ≤ 0.00035725) (hy : -0.00035725 ≤ v-y) :
    u+0.0002855 ≤ v := by linarith

theorem drift (a b n x l e w : ℝ) (h : a=b) :
    arrival a n x (l+e) (w-x*e)=arrival b n x l w := by
  unfold arrival
  rw [h]
  ring

theorem lengthTime (l m t : ℝ) :
    l+(t-l)=m+(t-m) := by ring

theorem waits (l : ℝ) (h : l ≤ 1.005) :
    0.115 ≤ 1.12-l := by linarith

theorem response (x y u v a : ℝ) (ha : a*(v-u)=y-x) :
    x-a*u=y-a*v := by linarith

theorem allFlights (x y u v a n b s w : ℝ) (ha : a*(v-u)=y-x) :
    arrival b n s (x-a*u) w=arrival b n s (y-a*v) w := by
  rw [response x y u v a ha]

theorem calibration (a : ℝ) :
  1-a*0^2*(0-1)^2=1 ∧ 1-a*1^2*(1-1)^2=1 := by constructor <;> ring

theorem secondControl (a : ℝ) (ha : 0.004 ≤ a) :
  1-a*(3/2)^2*(3/2-1)^2 ≤ 1-0.00225 := by linarith

theorem curvature (x p q : ℝ) (hx : x ≠ 0) :
  4*x*(x+3*(p^2/(4*x))-q/2)=4*x^2+3*p^2-2*x*q := by
  have h : p^2/(4*x)*(4*x)=p^2 :=
    div_mul_cancel₀ _ (mul_ne_zero (by norm_num) hx)
  linear_combination 3*h

theorem harmonic (e : ℝ) :
  (3*e/2+3*e^3/8)/3=e/2+e^3/8 := by ring

theorem detection (x y : ℝ) (h : 0.008^2 ≤ x^2+y^2) :
   0.005 < x ∨ x < -0.005 ∨ 0.005 < y ∨ y < -0.005 := by
  by_contra! z
  obtain ⟨a,b,c,d⟩ := z
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b),
    mul_nonneg (sub_nonneg.mpr c) (sub_nonneg.mpr d)]

theorem scale (a b l s w n o : ℝ) (h : a*b=1) :
   arrival o n (s*b) (l*a) w=arrival o n s l w := by
  unfold arrival
  linear_combination n*s*l*h
theorem velocityExpansion (c s K : ℝ) :
  2*(-c^2/8+K*s^2/8)+(c/2)^2=K*s^2/4 := by ring

theorem bendExpansion (c K : ℝ) :
  c+K*c/2-3*c/2=(K-1)*c/2 := by ring

theorem tuneLimit (K J : ℝ) :
  ((K-1)^2-(J-1)^2)/8=2*(K+J-2)*((K-1)/16-(J-1)/16) := by ring

theorem allCalibrations (h q k : ℝ) (eq : q=0) :
  h*(1-k*q)=h := by rw [eq];ring

theorem positiveTransfer (a q : ℝ) (cal : a*q<1) (s : ℝ) (hs : 0<s) :
   0<s*(1-a*q) := mul_pos hs (by linarith)
#print axioms twoSpeeds
#print axioms twoDirections
#print axioms errorSum
#print axioms accuracy
#print axioms distinguish
#print axioms drift
#print axioms lengthTime
#print axioms waits
#print axioms response
#print axioms allFlights
#print axioms calibration
#print axioms secondControl
#print axioms curvature
#print axioms harmonic
#print axioms detection
#print axioms scale
#print axioms velocityExpansion
#print axioms bendExpansion
#print axioms tuneLimit
#print axioms allCalibrations
#print axioms positiveTransfer
end Flight
