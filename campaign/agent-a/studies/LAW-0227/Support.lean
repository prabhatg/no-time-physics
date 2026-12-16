import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
open Real Finset
namespace Support

theorem inverse (x z a l : ℝ) :
    let t := z-x-l
    let y := x-(1-a)*t
    let w := x+a*t
    a*y+(1-a)*w=x ∧ w-y=t := by
  dsimp
  constructor <;> ring

theorem shares (p q x t : ℝ) (h : p+q≠0) :
    p*(x-q/(p+q)*t)+q*(x+p/(p+q)*t)=(p+q)*x := by field_simp; ring

theorem dipole (a t : ℝ) :
    a*((1-a)*t)^2+(1-a)*(a*t)^2≤t^2/4 := by
  nlinarith [sq_nonneg ((a-1/2)*t)]

theorem pair (a t u v g f : ℝ) (ha : 0≤a) (hb : a≤1)
    (p : |u-f+(1-a)*g|≤((1-a)*t)^2/2)
    (q : |v-f-a*g|≤(a*t)^2/2) :
    |a*u+(1-a)*v-f|≤t^2/8 := by
  have w := dipole a t
  have r := abs_le.mp p
  have s := abs_le.mp q
  have h : 0≤1-a := by linarith
  apply abs_le.mpr
  constructor
  · linarith [mul_le_mul_of_nonneg_left r.1 ha,mul_le_mul_of_nonneg_left s.1 h]
  · linarith [mul_le_mul_of_nonneg_left r.2 ha,mul_le_mul_of_nonneg_left s.2 h]

theorem gain (p q l : ℝ) :
    (p+q)/2*l-p*l=(q-p)*l/2 := by ring

theorem phase (f h e d x : ℝ) (a : |f-x|≤e) (b : |h-x|≤d) :
    |f-h|≤e+d := by
  have i := abs_le.mp a
  have j := abs_le.mp b
  apply abs_le.mpr
  constructor <;> linarith

theorem sumBound {ι : Type} (I : Finset ι) (w x : ι → ℝ) (b : ℝ)
    (h : ∀ i ∈ I, 0≤w i) (hx : ∀ i ∈ I, |x i|≤b) :
    |∑ i ∈ I,w i*x i| ≤ (∑ i ∈ I,w i)*b := by
  calc
    _ ≤ ∑ i ∈ I,|w i*x i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ I,w i*b := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul,abs_of_nonneg (h i hi)]
      exact mul_le_mul_of_nonneg_left (hx i hi) (h i hi)
    _ = _ := by rw [sum_mul]

theorem energy (p q : ℝ) : p+q=2*p+(q-p) := by ring

theorem momentum (a k l : ℝ) :
    (a*k-l)+((1-a)*k+l)=k := by ring

theorem kinetic (p q k l : ℝ) (hp : 0<p) (hq : 0<q) :
    (p/(p+q)*k-l)^2/(2*p)+(q/(p+q)*k+l)^2/(2*q)=
    k^2/(2*(p+q))+l^2*(p+q)/(2*p*q) := by
  have ht : 0<p+q := by linarith
  field_simp
  ring

theorem extra (s b : ℝ) (hs : 0≤s) 
    (e : (1+s)*(1+b)=2) (cap : s≤1/2) : 1/3≤b := by nlinarith

theorem telescope (n : ℕ) (x : ℕ → ℝ) (d : ℝ)
    (h : ∀ i, x (i+1)≤x i+d) : x n≤x 0+n*d := by
  induction n with
  | zero => simp
  | succ i ih =>
    push_cast
    linarith [h i]

theorem cut (s re a b : ℝ) (ha : 0≤a-b^2/2)
    (h : a-b^2/2≤re) (d : s^2+re^2≤1) : s^2≤1-(a-b^2/2)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0≤re+(a-b^2/2) by linarith)]

theorem window (x y t b e : ℝ) (u : |x-t|≤e) (v : |y-b|≤e)
    (h : 2*e<t-b) : y<x := by linarith [(abs_le.mp u).1,(abs_le.mp v).2]

theorem flux (x y r : ℝ) (p : 0<r) (h : x*r=y*r/2) : 2*x=y := by
  have t : (2*x-y)*r=0 := by linarith
  linarith [(mul_eq_zero.mp t).resolve_right p.ne']

theorem lag (v t : ℝ) (h : 0≤t) (k : v≤1) : v*t≤t := by nlinarith

#print axioms inverse
#print axioms shares
#print axioms dipole
#print axioms pair
#print axioms gain
#print axioms phase
#print axioms sumBound
#print axioms energy
#print axioms momentum
#print axioms kinetic
#print axioms extra
#print axioms telescope
#print axioms cut
#print axioms window
#print axioms flux
#print axioms lag
end Support
