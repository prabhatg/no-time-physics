import Mathlib
namespace L499
open Finset
variable {ι : Type*} (S : Finset ι)
variable (a b c d e f g h k m p q r s t u v w x y z : ℝ)

-- A static energy-shell vertex and a persistent record.
theorem vertex (hn : a^2+b^2=1) :
    (a*x-b*y)^2+(b*x+a*y)^2=x^2+y^2 := by
  linear_combination (x^2+y^2)*hn
theorem shell (h : x+y=z) : (x+a)+(y-a)=z := by linarith
theorem exit (hp : p+q=1) : p*x+q*x=x := by
  linear_combination x*hp
theorem ledger (n : ℕ) :
    (∑ i ∈ range n, (1-s)*s^i)+s^n=1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,pow_succ]
    linarith
theorem density (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a+b=1) :
    4*a*b ≤ 1 := by nlinarith [sq_nonneg (a-b)]
theorem echoNull (h : d=0) : x*d=0 := by simp [h]
theorem noExternalTick (h : a=b) : x*a-x*b=0 := by rw [h]; ring

-- Real coordinates of C = (1-s)/(1-s z), |z|=1
theorem den (hz : x^2+y^2=1) :
    (1-s*x)^2+(s*y)^2=1+s^2-2*s*x := by
  linear_combination s^2*hz
theorem lowerDen (hs : 0 ≤ s) (ht : s<1) (hx : x≤1) :
    0<1+s^2-2*s*x := by nlinarith [sq_pos_of_pos (show 0<1-s by linarith)]
theorem upperDen (hs : 0 ≤ s) (hx : -1≤x) :
    1+s^2-2*s*x ≤ (1+s)^2 := by nlinarith
theorem circle (hu : (1-s*x)*u+s*y*v=1-s)
    (hv : (1-s*x)*v-s*y*u=0) (hz : x^2+y^2=1) :
    (u-1)^2+v^2=s^2*((u-1)^2+v^2+2*(u-1)+1) + 2*s*(1-u) - s^2 := by
  linear_combination (u-1+s+s*x*u-s*y*v)*hu + (v+s*x*v+s*y*u)*hv + s^2*(u^2+v^2)*hz
theorem locus (h : (u-1)^2+v^2=s^2*((u-1)^2+v^2+2*(u-1)+1) + 2*s*(1-u) - s^2)
    (hs : s<1) : (1+s)*(u^2+v^2)=2*u-(1-s) := by
  apply mul_left_cancel₀ (show 1-s ≠ 0 by linarith)
  linarith
theorem realFloor (h : (1+s)*(u^2+v^2)=2*u-(1-s))
    (hs : 0 ≤ s) (hu : u≤1) : 1-s ≤ (1+s)*u := by
  by_cases h1 : u=1
  · rw [h1]; linarith
  have h2 : 0<1-u := by linarith
  apply le_of_mul_le_mul_left _ h2
  nlinarith [mul_nonneg (show 0 ≤ 1+s by linarith) (sq_nonneg v)]
theorem fairFloor (h : 1-(1:ℝ)/2 ≤ (1+1/2)*u) :
    1≤3*u ∧ 1≤9*(u^2+v^2) := by constructor <;> nlinarith [sq_nonneg v]
theorem oddPair (h : 1≤9*(u^2+v^2)) (hp : 2*p=1-(u^2+v^2)) : 9*p≤4 := by linarith
theorem hanle (h : 1≤3*u) (ha : 0 ≤ a) (hr : r*(1+a*u)=1-a*u)
    (hp : 0 ≤ r) : r*(3+a) ≤ 3-a := by
  nlinarith [mul_nonneg (show 0 ≤ a*(1+r) by positivity) (show 0 ≤ 3*u-1 by linarith)]
theorem survivalCost (h : 1-s ≤ (1+s)*u) : 1-u≤(1+u)*s := by linarith
theorem countGap (h : (1+s)*(u^2+v^2)=2*u-(1-s)) :
    (1+s)*(u-(u^2+v^2))=(1-s)*(1-u) := by linarith
theorem noMatch (h : (1-s)*(1-u)=0) (hs : s<1) : u=1 := by
  rcases mul_eq_zero.mp h with hl|hr <;> linarith

-- Moment comparison of independent clocks
theorem pair (P X Y : ι → ℝ) :
    (∑ i ∈ S, ∑ j ∈ S, P i * P j * (X i*X j+Y i*Y j)) =
    (∑ i ∈ S, P i*X i)^2+(∑ i ∈ S, P i*Y i)^2 := by
  rw [sq,sq,Finset.sum_mul,Finset.sum_mul,← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  rw [mul_sum,mul_sum,← sum_add_distrib]
  apply sum_congr rfl
  intro j hj
  ring
theorem challenge (hn : u=u^2+v^2) : (2*u-1)^2+(2*v)^2=1 := by linarith
theorem prompt (hs : 0 ≤ s) (ht : s<1) :
    (1-s)/2+(1-s^2)/2/(1-s)=1 := by
  have hn : 1-s ≠ 0 := by linarith
  field_simp <;> ring
theorem feedback (hz : x^2+y^2=1) :
    (x-s)^2+y^2=(1-s*x)^2+(s*y)^2 := by
  linear_combination (1-s^2)*hz
theorem cayley (h : k*(1+s)=1-s) :
    (1+s)*(k*x)=(1-s)*x := by linear_combination x*h
theorem pole (hu : u+x*v=1) (hv : v=x*u) :
    (1+x^2)*u=1 ∧ (1+x^2)*v=x ∧ u=u^2+v^2 := by
  constructor
  · linear_combination hu-x*hv
  constructor
  · linear_combination x*hu+hv
  · linear_combination -u*hu-v*hv
theorem doubleAngle : (1+k^2*x^2)^2-(1-k^2*x^2)^2=(2*k*x)^2 := by ring
theorem harmonicMiss (h : (1-k^2*x^2)*y=2*x) (hk : 0<k) (hx : 0<x) :
    y≠2*x := by
  intro he
  rw [he] at h
  have ht : 0<k^2*x^3 := by positivity
  linarith
theorem point : (1-(1:ℝ)/9)*(9/4)=2 := by norm_num
theorem fairSecond : ((1:ℝ)+ (9/4)^2)*(16/97)=1 := by norm_num
theorem continuousSecond : ((1:ℝ)+ 2^2)*(1/5)=1 := by norm_num
theorem gap : (1:ℝ)/5-16/97=17/485 := by norm_num
theorem independentSteps (h : x*y=0) (hx : 0<x) : y=0 :=
  (mul_eq_zero.mp h).resolve_left hx.ne'
theorem finitePrefix (n : ℕ) (h : 0 ≤ s) : 0 ≤ s^n := pow_nonneg h n
theorem signSwap : (a+b)^2-(a-b)^2=4*a*b := by ring
end L499
#print axioms L499.vertex
#print axioms L499.shell
#print axioms L499.exit
#print axioms L499.ledger
#print axioms L499.density
#print axioms L499.echoNull
#print axioms L499.noExternalTick
#print axioms L499.den
#print axioms L499.lowerDen
#print axioms L499.upperDen
#print axioms L499.circle
#print axioms L499.locus
#print axioms L499.realFloor
#print axioms L499.fairFloor
#print axioms L499.oddPair
#print axioms L499.hanle
#print axioms L499.survivalCost
#print axioms L499.countGap
#print axioms L499.noMatch
#print axioms L499.pair
#print axioms L499.challenge
#print axioms L499.prompt
#print axioms L499.feedback
#print axioms L499.cayley
#print axioms L499.pole
#print axioms L499.doubleAngle
#print axioms L499.harmonicMiss
#print axioms L499.point
#print axioms L499.fairSecond
#print axioms L499.continuousSecond
#print axioms L499.gap
#print axioms L499.independentSteps
#print axioms L499.finitePrefix
#print axioms L499.signSwap
