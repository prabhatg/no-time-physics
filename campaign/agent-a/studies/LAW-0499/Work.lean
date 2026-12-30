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
  have h2 : 0<1-u := sub_pos.mpr (lt_of_le_of_ne hu h1)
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
-- Finite lossless feedback: the internal norm cancels.
theorem stationaryFlux (hu : a^2+b^2=1)
    (he : (b*x-a*y)^2=y^2) : (a*x+b*y)^2=x^2 := by
  linear_combination (x^2+y^2)*hu - he
theorem binaryExit (hz : x^2+y^2=1) :
    s*((1+x)^2+y^2)+(1-s)^2=(1+s*x)^2+(s*y)^2 := by
  linear_combination (s-s^2)*hz
theorem memoryRevival (hs : s=1/2) (hn : p*(1+s)^2=(1-s)^2) :
    1-2*p=7/9 := by rw [hs] at hn; linarith
theorem memoryDark (hs : s<1) (hn : p*(1-s)^2=(1-s)^2) :
    1-2*p= -1 := by
  have hp : p=1 := mul_right_cancel₀ (pow_ne_zero 2 (sub_ne_zero.mpr hs.ne'))
    (by simpa using hn : p*(1-s)^2=1*(1-s)^2)
  linarith
theorem anchor (ha : 0 ≤ r) (hb : 0 ≤ t) (hx : 1-r ≤ a*(1+r))
    (ht : t*(3+a) ≤ 3-a) : t*(2+r) ≤ 1+2*r := by
  have h := mul_le_mul_of_nonneg_right hx (show 0 ≤ 1+t by linarith)
  have g := mul_le_mul_of_nonneg_right ht (show 0 ≤ 1+r by linarith)
  linarith
theorem twice (h : x^2+y^2=1) :
    1-(x^2-y^2)=2*(1-x)*(1+x) := by linear_combination h
theorem twoGap (h : d=4*(1-x)) : 8*(1-x^2)=4*d-d^2/2 := by rw [h]; ring
theorem plateau (hx : 4*d-d^2/2=4*d) : d=0 := by nlinarith
theorem secondFlip : (1:ℝ)+4*4-4^2/2=9 := by norm_num
theorem shiftedTail (n : ℕ) (hs : s<1) :
    (1-s)/2+((1+s)/2)*((∑ i ∈ range n,(1-s)*s^i)+s^n)=1 := by
  rw [ledger s n]
  ring
-- Every real or imaginary component of a product of block preserving matrices stays block preserving.
theorem blockProduct (E : ι → ℝ) (U V : ι → ι → ℝ)
    (hu : ∀ i j, E i ≠ E j → U i j = 0)
    (hv : ∀ i j, E i ≠ E j → V i j = 0)
    (i j : ι) (h : E i ≠ E j) :
    (∑ k ∈ S, U i k * V k j) = 0 := by
  apply sum_eq_zero
  intro k hk
  by_cases ht : E i = E k
  · rw [hv k j (by intro hkj; exact h (ht.trans hkj)), mul_zero]
  · rw [hu i k ht, zero_mul]
theorem marginalZero (h : a ≠ b) (H : a+x ≠ b+x → c=0) : c=0 := by
  apply H
  intro hh
  exact h (add_right_cancel hh)
theorem jointGain (h : a+b=1) : 4*a*b+(a-b)^2=1 := by
  linear_combination (a+b+1)*h
theorem populationBound (h : x^2+y^2 ≤ a*b) :
    4*(x^2+y^2) ≤ (a+b)^2-(a-b)^2 := by linarith
theorem withinSector (h : x^2+y^2+z^2=r^2) :
    x^2+y^2 ≤ r^2 := by nlinarith
theorem finiteGapCost (h : x>0) (n : ℕ) (hn : (n:ℝ)*x ≤ b) :
    (n:ℝ) ≤ b/x := (le_div_iff₀ h).mpr hn
-- Finite real Gram representation. Weight square roots and real/imaginary
-- parts are absorbed into the coordinates. A Gram witness is a model input.
def Gram (A B C : ℝ) : Prop :=
  ∃ n : ℕ, ∃ X Y : Fin n → ℝ,
  A = ∑ i, X i ^ 2 ∧ B = ∑ i, X i * Y i ∧ C = ∑ i, Y i ^ 2

theorem residual {A B C : ℝ} (h : Gram A B C) (t : ℝ) :
    0 ≤ A - 2*t*B + t^2*C := by
  obtain ⟨n,X,Y,rfl,rfl,rfl⟩ := h
  rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_nonneg
  intro i hi
  nlinarith [sq_nonneg (X i-t*Y i)]

theorem project {A B C : ℝ} (h : Gram A B C) (hc : 0<C) : B^2 ≤ A*C := by
  have v := mul_nonneg (residual h (B/C)) (le_of_lt hc)
  have e : (A-2*(B/C)*B+(B/C)^2*C)*C = A*C-B^2 := by field_simp <;> ring
  rw [e] at v
  linarith

theorem twoReadings {A B C D E F : ℝ}
    (h : ∀ x y : ℝ, Gram A (x*B+y*D) (x^2*C+2*x*y*E+y^2*F))
    (hd : 0<C*F-E^2) :
    F*B^2-2*E*B*D+C*D^2 ≤ A*(C*F-E^2) := by
  let x := F*B-E*D
  let y := C*D-E*B
  let z := C*F-E^2
  have hz : 0<z := hd
  have r0 := mul_nonneg (residual (h x y) (1/z)) (sq_nonneg z)
  have e : (A-2*(1/z)*(x*B+y*D)+(1/z)^2*(x^2*C+2*x*y*E+y^2*F))*z^2 =
      A*z^2 - 2*z*(x*B+y*D)+(x^2*C+2*x*y*E+y^2*F) := by
    field_simp <;> ring
  rw [e] at r0
  apply le_of_mul_le_mul_left _ hd
  dsimp [x,y,z] at r0
  linarith

theorem cor492 {J R T : ℝ} (hc : 2*J ≤ 5*R)
    (h : Gram (16*J-6*R) (13*R+9*T) (16*J-6*R)) :
    2*R ≤ 3*(3*R-T) := by
  have h1 := residual h 1
  linarith
theorem cor494 {P M A B C D : ℝ}
    (hr : Gram (1-P) M M)
    (hp : Gram A C A) (hm : Gram B D B) :
    (2*P ≤ 1 ∧ C ≤ A) ∨ (2*M ≤ 1 ∧ D ≤ B) := by
  have h1 := residual hr 1
  have h2 := residual hp 1
  have h3 := residual hm 1
  by_cases e : 2*P ≤ 1
  · exact Or.inl ⟨e,by linarith⟩
  · exact Or.inr ⟨by linarith,by linarith⟩
theorem cor495arm {A V I H : ℝ}
    (h : Gram A (H*V) I) (hi : 0<I) (ha : A ≤ 1-V^2) :
    (1+H^2/I)*V^2 ≤ 1 := by
  have hb := project h hi
  have hc := mul_le_mul_of_nonneg_right ha hi.le
  field_simp
  apply (div_le_iff₀ hi).mpr
  linarith
theorem cor495 {A D V W I H : ℝ} (hi : 0<I)
    (h : Gram A (H*V) I) (ha : A ≤ 1-V^2)
    (g : Gram D (H*W) I) (hd : D ≤ 1-W^2) :
    (1+H^2/I)*(V*W) ≤ 1 := by
  have v1 := cor495arm h hi ha
  have v2 := cor495arm g hi hd
  have h0 : 0 ≤ 1+H^2/I := by positivity
  nlinarith [mul_nonneg h0 (sq_nonneg (V-W))]
theorem cor497 {L P : ℝ} (h : Gram L (P/3) (1/3)) : P^2 ≤ 3*L := by
  have h1 := residual h P
  linarith
theorem cor498 {L V : ℝ} (hv : 0 ≤ V)
    (h : Gram (1-L) 1 (4*V+1)) : (4*V+1)*L ≤ 4*V := by
  have h1 := project h (by linarith)
  linarith
theorem cor499 {A R : ℝ} (h : Gram A R 1) (ha : A ≤ 1) :
    R^2 ≤ 1 := by
  have h1 := project h (by norm_num)
  linarith
theorem simultaneous {A B D : ℝ}
    (h : ∀ x y : ℝ, Gram A (x*B+y*D) (x^2*1+2*x*y*0+y^2*1)) :
    B^2+D^2 ≤ A := by
  have ht := twoReadings (C:=1) (E:=0) (F:=1) h (by norm_num)
  linarith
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
#print axioms L499.stationaryFlux
#print axioms L499.binaryExit
#print axioms L499.memoryRevival
#print axioms L499.memoryDark
#print axioms L499.anchor
#print axioms L499.twice
#print axioms L499.twoGap
#print axioms L499.plateau
#print axioms L499.secondFlip
#print axioms L499.shiftedTail
#print axioms L499.blockProduct
#print axioms L499.marginalZero
#print axioms L499.jointGain
#print axioms L499.populationBound
#print axioms L499.withinSector
#print axioms L499.finiteGapCost
#print axioms L499.residual
#print axioms L499.project
#print axioms L499.twoReadings
#print axioms L499.cor492
#print axioms L499.cor494
#print axioms L499.cor495arm
#print axioms L499.cor495
#print axioms L499.cor497
#print axioms L499.cor498
#print axioms L499.cor499
#print axioms L499.simultaneous
