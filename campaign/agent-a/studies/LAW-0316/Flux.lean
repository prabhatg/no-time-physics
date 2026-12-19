import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity

namespace Flux
open Finset
-- A static walk that visits s has two paths to it from the boundary.
theorem envelope {ι : Type} (S : Finset ι) (length tension : ι → ℝ)
    (a m l r d : ℝ) (hm : 0 ≤ m) (hl : d ≤ l) (hr : d ≤ r)
    (hp : ∀ i ∈ S, 0 ≤ length i) (ht : ∀ i ∈ S, a ≤ tension i) :
    (∑ i ∈ S, length i)*a + 2*m*d ≤
    (∑ i ∈ S, length i*tension i) + m*(l+r) := by
  rw [sum_mul]
  apply add_le_add
  · exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (ht i hi) (hp i hi)
  · nlinarith [mul_le_mul_of_nonneg_left hl hm, mul_le_mul_of_nonneg_left hr hm]

noncomputable def tension (p q : ℝ) := (p^2+p*q+q^2+3*p+3*q)/4
theorem drop (p q : ℝ) :
    tension p q - tension (p-1) q = (2*p+q+2)/4 := by unfold tension;ring
theorem descent (p q : ℝ) (hp : q ≤ p) :
    (2*(p-1)+q+2)/4 < (2*p+q+2)/4 ∧
    (2*q+(p-1)+2)/4 < (2*p+q+2)/4 := by constructor <;> linarith
theorem balance (p q : ℝ) (h : q+1<p) :
    tension (p-1) (q+1) < tension p q := by unfold tension;linarith
theorem threshold (M F x t : ℝ) (h : 0 < F) :
    t*x ≤ (t-F)*x+2*M ↔ x ≤ 2*M/F := by
  rw [le_div_iff₀ h]; constructor <;> intro e <;> linarith
theorem gauss (l a b r : ℤ) : (a-l)+(r-a)=(b-l)+(r-b) := by omega

-- Bits a,b equal 1 on a daughter segment. Bond i has cumulative left width u.
theorem bond (u a b : ℝ) :
    (1-u)*a*(1-b)+u*b*(1-a) = a*(1-b)+u*(b-a) := by ring
theorem tilt (p u a b : ℝ) :
    u*(b-a)+(u-p)*a = u*b-p*a := by ring
theorem runCost (m r x : ℝ) (h : x < 1) (hr : 1 ≤ r) (hm : 0 < m) :
    0 < 2*m*(r-x) := by have : 0 < r-x := by linarith
                        positivity

-- Insert a leaf before its parent in a fixed order. Each additional possible
-- insertion multiplies all earlier terms by e/(e+c) and adds 1/(e+c).
noncomputable def slots (c : ℝ) : List ℝ → ℝ
  | [] => 1/c
  | e::es => 1/(e+c) + e/(e+c)*slots c es

theorem insertion (c : ℝ) (hc : 0 < c) (es : List ℝ) (he : ∀ e ∈ es, 0 ≤ e) :
    slots c es = 1/c := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have h := he e (by simp)
    have hu : 0 < e+c := by linarith
    rw [slots,ih (fun a ha => he a (by simp [ha]))]
    have eq : 1/(e+c) + e/(e+c)*(1/c) = (c+e)/((e+c)*c) := by field_simp;ring
    rw [eq,add_comm c e,← div_div,div_self hu.ne']

theorem bothSides (c d : ℝ) (hc : 0 < c) (hd : 0 < d) (es fs : List ℝ)
    (he : ∀ e ∈ es, 0 ≤ e) (hf : ∀ f ∈ fs, 0 ≤ f) :
    slots c es + slots d fs = 1/c + 1/d := by
  rw [insertion c hc es he,insertion d hd fs hf]

theorem leafSum {ι : Type} (S : Finset ι) (w : ι → ℝ) (left right : ι → List ℝ)
    (c d : ℝ) (hc : 0 < c) (hd : 0 < d)
    (hl : ∀ i, ∀ e ∈ left i, 0 ≤ e) (hr : ∀ i, ∀ e ∈ right i, 0 ≤ e) :
    (∑ i ∈ S, w i*(slots c (left i)+slots d (right i))) =
    (∑ i ∈ S, w i)*(1/c+1/d) := by
  rw [sum_mul]
  exact sum_congr rfl fun i _ => by rw [bothSides c d hc hd _ _ (hl i) (hr i)]

theorem linkFactor (m u : ℝ) (hm : 0 < m) (hp : 0 < u) (hl : u < 1) :
    1/(2*m*(1-u)) + 1/(2*m*u) = 1/(2*m*u*(1-u)) := by
  have h : 0 < 1-u := by linarith
  field_simp
  ring

theorem nonlocalSplit (m k a b : ℝ) (hm : 0 < m) (hk : 0 < k)
    (one : a*b=k*(2*m*(1/2)*(1-1/2)))
    (two : a*b=k*(2*m*(1/4)*(1-1/4))) : False := by
  nlinarith [mul_pos hk hm]
theorem midpoint (x : ℝ) : x*(1-x) ≤ 1/4 := by nlinarith [sq_nonneg (x-1/2)]
theorem signRival (d k : ℝ) :
    (-k*d+k^2)^2-(-k*d-k^2)^2= -4*d*k^3 := by ring
theorem early (t e k : ℝ) (he : 0 < e) (hk : 0 < k) (ht : 0 < t) :
    0 < t^2*k^2*e := by positivity
theorem boundHeavy (m e h p : ℝ) (hm : 0 < m) (h1 : 2*m*p ≤ e+h) :
    p ≤ (e+h)/(2*m) := by rw [le_div_iff₀ (by positivity : 0 < 2*m)];linarith
theorem tailBound (a b p : ℝ) (h : a ≤ b+p) (ha : p ≤ a) :
    (a-p)^2 ≤ b^2 := by nlinarith [mul_nonneg (show 0 ≤ b-a+p by linarith) (show 0 ≤ b+a-p by linarith)]
theorem width (d k : ℝ) : 4*k^2 + d^2 ≥ 4*k^2 := by nlinarith [sq_nonneg d]
theorem bounce (m f r : ℝ) (h : f*r=m) : 2*m*r-f*r^2=m*r := by rw [← h];ring
theorem release (q e : ℝ) : (e^2-(e-q)^2)/2=q*e-q^2/2 := by ring
theorem work (m f t r : ℝ) (h : f^2*r^2=m^2+(f*t)^2) :
    (f*(2*r))^2=4*(m^2+(f*t)^2) := by nlinarith
theorem boost (u v b : ℝ) (h : 0 < b) : u*b*(v/b)=u*v := by field_simp;ring
theorem clock (x : ℝ) (hx : 0 ≤ x) :
    (Real.sqrt x - 1)^2 ≤ (x-1)^2 := by
  have h := mul_le_mul_of_nonneg_left (show (1:ℝ) ≤ (Real.sqrt x+1)^2 by
    nlinarith [Real.sqrt_nonneg x]) (sq_nonneg (Real.sqrt x-1))
  calc
    _ ≤ (Real.sqrt x-1)^2*(Real.sqrt x+1)^2 := by simpa using h
    _ = (x-1)^2 := by rw [← mul_pow];congr 1;nlinarith [Real.sq_sqrt hx]
theorem ruler (t l : ℝ) (ht : 0 ≤ t) (hl : l ≤ t) :
    Real.sqrt (t^2)-Real.sqrt ((t-l)^2)=l := by
  rw [Real.sqrt_sq ht, Real.sqrt_sq (by linarith : 0 ≤ t-l)];ring
end Flux
#print axioms Flux.envelope
#print axioms Flux.drop
#print axioms Flux.descent
#print axioms Flux.balance
#print axioms Flux.threshold
#print axioms Flux.gauss
#print axioms Flux.bond
#print axioms Flux.tilt
#print axioms Flux.runCost
#print axioms Flux.insertion
#print axioms Flux.bothSides
#print axioms Flux.leafSum
#print axioms Flux.linkFactor
#print axioms Flux.nonlocalSplit
#print axioms Flux.midpoint
#print axioms Flux.signRival
#print axioms Flux.early
#print axioms Flux.boundHeavy
#print axioms Flux.tailBound
#print axioms Flux.width
#print axioms Flux.bounce
#print axioms Flux.release
#print axioms Flux.work
#print axioms Flux.boost
#print axioms Flux.clock
#print axioms Flux.ruler
