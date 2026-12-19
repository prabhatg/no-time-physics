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
    have eq : 1/(e+c) + e/(e+c)*(1/c) = (c+e)/((e+c)*c) := by field_simp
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
namespace Layer
-- A chain is witnessed by the number of strict steps. Strict transitivity
-- is not needed for the final-step argument.
variable {α : Type*} (r : α → α → Prop) (root : α)
inductive Reach : α → ℕ → Prop
| start : Reach root 0
| step {x y n} : Reach x n → r x y → Reach y (n+1)

def Longest (x : α) (n : ℕ) : Prop :=
  Reach r root x n ∧ ∀ m, Reach r root x m → m ≤ n

theorem strict {x y : α} {n m : ℕ} (a : Longest r root x n)
    (b : Longest r root y m) (e : r x y) : n < m :=
  b.2 (n+1) (Reach.step a.1 e)

theorem antichain {x y : α} {n : ℕ} (a : Longest r root x n)
    (b : Longest r root y n) : ¬ r x y ∧ ¬ r y x := by
  exact ⟨fun e => Nat.lt_irrefl n (strict r root a b e),fun e => Nat.lt_irrefl n (strict r root b a e)⟩

-- Moving d from source to target decreases oriented flux by d.

theorem localGauss (o i f x y d : ℤ) :
    (o+(f-d)-(x-d)=o+f-x) ∧ (i-(f-d)-(y+d)=i-f-y) ∧
    x-d+(y+d)=x+y := by omega

theorem anyEvent (v u w : α) [DecidableEq α] (outflow charge d : ℤ) :
    (outflow - (if v=u then d else 0) + (if v=w then d else 0))
    -(charge - (if v=u then d else 0) + (if v=w then d else 0)) =
    outflow-charge := by ring

theorem pairWork (a m q : ℝ) (res : a*(q-1/2)=2*m) :
    a*q^2/2 = a*(q-1)^2/2 + m + m := by linarith
theorem twoSite : (4:ℝ)*1^2/2 = 4*(1-1)^2/2+1+1 := by norm_num
theorem localBlock (a b u : ℝ) (comm : a*u=u*b) (hne : a ≠ b) : u=0 := by
  have h : (a-b)*u=0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hne)
theorem degenerate (m f h : ℝ) (hf : f=h+2*m) (u v : ℝ) (norm : u^2+v^2=1) :
    u^2*f+v^2*(h+2*m)=f := by rw [← hf,← add_mul,norm,one_mul]
theorem adjoint (u v t : ℝ) (n : u^2+v^2=1) :
    (t*u)^2+(t*v)^2=t^2 := by rw [mul_pow,mul_pow,← mul_add,n,mul_one]
theorem noise (p : ℝ) : p*(1-p) = 1/4-(p-1/2)^2 := by ring
end Layer
#print axioms Layer.strict
#print axioms Layer.antichain
#print axioms Layer.localGauss
#print axioms Layer.anyEvent
#print axioms Layer.pairWork
#print axioms Layer.twoSite
#print axioms Layer.localBlock
#print axioms Layer.degenerate
#print axioms Layer.adjoint
#print axioms Layer.noise
namespace Cover
theorem cutoff (s p q : ℤ) : s+p-q+q = s+p := by omega
theorem shiftGauss (l r p q u v : ℤ) (same : p-q=u-v) :
    (l+p-u)-(r+q-v)=l-r := by omega
theorem obstruction (a m g : ℝ) (hm : a < 4*m) (e : (a/2)*g=2*m*g) : g=0 := by
  have h : (a/2-2*m)*g=0 := by linarith
  exact (mul_eq_zero.mp h).resolve_left (by linarith)
theorem noiseBound (x y c t : ℝ) (hx : 0<x)
    (pos : ∀ s r : ℝ, 0 ≤ x*(s^2+r^2)+2*(c*s+t*r)+y) :
    t^2 ≤ x*y-c^2 := by
  have h := pos (-c/x) (-t/x)
  have eq : x*((-c/x)^2+(-t/x)^2)+2*(c*(-c/x)+t*(-t/x))+y=(x*y-c^2-t^2)/x := by field_simp;ring
  rw [eq] at h
  have := (le_div_iff₀ hx).mp h
  linarith
theorem continuity {ι : Type} (s : Finset ι) (j : ι → ι → ℝ)
    (antisymm : ∀ a b, j a b = - j b a) :
    (∑ a ∈ s, ∑ b ∈ s, j a b)=0 := by
  have e : (∑ a ∈ s, ∑ b ∈ s, j a b)= -(∑ b ∈ s, ∑ a ∈ s, j b a) := by
    conv_lhs => rw [Finset.sum_comm]
    rw [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro b _
    rw [← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun a _ => antisymm a b
  linarith
end Cover
#print axioms Cover.cutoff
#print axioms Cover.shiftGauss
#print axioms Cover.obstruction
#print axioms Cover.noiseBound
#print axioms Cover.continuity
