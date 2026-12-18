import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace LinkTest
theorem ultraviolet (z m y : ℝ) (p : 0<z) (h : z^2*y ≤ m) (u : m<z) :
    y<1/z := by
  rw [lt_div_iff₀ p]
  apply (mul_lt_mul_left p).mp
  nlinarith [show z*(y*z)=z^2*y by ring]
theorem dressing (x y c u : ℝ) (h : y ≤ u*x) (p : 0 ≤ c) :
    x+c*y ≤ (1+c*u)*x := by nlinarith [mul_le_mul_of_nonneg_left h p]
theorem linearBound (D E s U : ℝ) (p : 0<E) (q : E≤D) (t : 0≤s)
    (w : s≤U) (m : U*D<1) :
    E/(1-s*E) ≤ E/(1-U*D) := by
  have k := mul_le_mul w q p.le (le_trans t w)
  exact div_le_div_of_nonneg_left p.le (by linarith) (by linarith)
theorem finiteClass {ι : Type} (T : Finset ι) (s w : ι → ℝ) (D E U : ℝ)
    (p : 0<E) (q : E≤D) (m : U*D<1)
    (h : ∀ i ∈ T, 0 ≤ s i ∧ s i ≤ U ∧ 0 ≤ w i) :
    ∑ i ∈ T, w i * (E/(1-s i*E)) ≤ (∑ i ∈ T, w i)*(E/(1-U*D)) := by
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left
    (linearBound D E (s i) U p q (h i hi).1 (h i hi).2.1 m) (h i hi).2.2
theorem classPole (D E M : ℝ) (hm : M≤(135/1000)) (hp : 0<E) (hd : (612/1000)<D)
    (bound : D≤E+M*(E/(788/1000))) : (52/100)<E := by
  nlinarith [mul_le_mul_of_nonneg_right hm hp.le]
theorem exterior (r E : ℝ) (h : 1≤r) (j : (52/100)≤E) : 0.508<E*r^2 := by
  nlinarith [mul_le_mul_of_nonneg_left (show 1≤r^2 by nlinarith) (show 0≤E by linarith)]
theorem noRoot (a b : ℝ) (h : |a|<b) : b+a≠0 := by
  have := (abs_lt.mp h).1
  linarith
theorem cone (a b : ℝ) (h : a+b/2=1) (j : a+b= -1) :
    a=3 ∧ b= -4 := by constructor <;> linarith
theorem signedWeight (k : ℝ) : 3-4*((k+2)/2)= -1-2*k := by ring
theorem threshold (r E a : ℝ) (p : 0<E) : (r^2*E<a ↔ r^2<a/E) := by
  rw [lt_div_iff₀ p]
theorem strictCut (E r : ℝ) (p : 1≤r) (q : 2.90<E) : 1.524<E*r^2 := by
  nlinarith [mul_le_mul_of_nonneg_left (show 1≤r^2 by nlinarith) (show 0≤E by linarith)]
theorem conjugate (x y : ℝ) (p : 0<y) :
    0 < x^2+y^2 := by nlinarith [sq_nonneg x]
theorem branchRate (a b u v : ℝ) (x : a=u^2-v^2) (y : b=2*u*v) :
    a^2+b^2=(u^2+v^2)^2 := by rw [x,y]; ring
theorem rational (z m u : ℝ) :
    4*(z*(z+m)+u*m)=(2*z+m)^2+m*(4*u-m) := by ring
theorem rationalFail (z m u : ℝ) (p : 0<m) (q : m<4*u) :
    z*(z+m)+u*m≠0 := by
  nlinarith [rational z m u, sq_nonneg (2*z+m), mul_pos p (sub_pos.mpr q)]
theorem volume (l n d : ℝ) (p : l≠0) : n/l^4*(l*d)^4=n*d^4 := by
  field_simp
  ring
theorem overlap (x : ℝ) : (1-x)^3*(1+x)=1-2*x+2*x^3-x^4 := by ring
theorem clock (A B : ℝ) : 2*A^2-2*B^2=2*(A-B)*(A+B) := by ring
theorem zeroLog (c r : ℝ) (h : 0<c) (p : 1≤r) : c/r^2-c=0 ↔ r=1 := by
  constructor
  · intro a
    have e := (div_eq_iff (show r^2≠0 by positivity)).mp (sub_eq_zero.mp a)
    by_contra n
    have j : 1 < r := lt_of_le_of_ne p (Ne.symm n)
    have : r^2>1 := by nlinarith [mul_pos (sub_pos.mpr j) (show 0 < r+1 by linarith)]
    nlinarith [mul_pos h (sub_pos.mpr this)]
  · intro e
    rw [e]; norm_num
theorem hubble (h : ℝ) : 6/(1/(2*h^2))=12*h^2 := by
  field_simp
  ring
theorem matterClock (x y : ℝ) (p : 0<x) (q : 0<y) :
    6/(x+y)<6/x := by
  exact div_lt_div_of_pos_left (by norm_num) p (by linarith)
theorem constantFactor (p h : ℝ) :
    (p+h)*(p+2*h)=p^2+3*h*p+2*h^2 := by ring
theorem detector (x a b : ℝ) (h : x^2*a=4*b) (j : x≠0) : a=4*b/x^2 := by
  rw [eq_div_iff (pow_ne_zero 2 j),mul_comm]; exact h
theorem ambiguity (a b : ℝ) (p : (1/100:ℝ)^2*a=(1/10:ℝ)^2*b) :
    a=100*b := by linarith
theorem action (x y dx dy : ℝ) : (x+dx)*(y+dy)-x*y=x*dy+dx*y+dx*dy := by ring
end LinkTest
#print axioms LinkTest.ultraviolet
#print axioms LinkTest.dressing
#print axioms LinkTest.linearBound
#print axioms LinkTest.finiteClass
#print axioms LinkTest.classPole
#print axioms LinkTest.exterior
#print axioms LinkTest.noRoot
#print axioms LinkTest.cone
#print axioms LinkTest.signedWeight
#print axioms LinkTest.threshold
#print axioms LinkTest.strictCut
#print axioms LinkTest.conjugate
#print axioms LinkTest.branchRate
#print axioms LinkTest.rational
#print axioms LinkTest.rationalFail
#print axioms LinkTest.volume
#print axioms LinkTest.overlap
#print axioms LinkTest.clock
#print axioms LinkTest.zeroLog
#print axioms LinkTest.hubble
#print axioms LinkTest.matterClock
#print axioms LinkTest.constantFactor
#print axioms LinkTest.detector
#print axioms LinkTest.ambiguity
#print axioms LinkTest.action
