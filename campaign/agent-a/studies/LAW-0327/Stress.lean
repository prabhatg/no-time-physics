import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Stress

-- Angular balance after p / density = a (1-x), D = -b sin(theta).
theorem pressure (u a m A b x y : ℝ) (unit : x^2+y^2=1) :
    a*(1-x)+u/2*(m*(1-x)-a*b*y^2+(1+a*(1-x))*(A+b*(1-x)))=
    u*A/2+(a+u*(m+a*A+b)/2)*(1-x)+u*a*b*(x^2-x) := by
  linear_combination (-u*a*b/2)*unit

-- For bounded stress at every positive unwrapped phase in the discrete
-- quarter-phase subsequence, the coefficient of winding must vanish.
theorem wind (B L K t : ℝ) (ht : 0<t) (hK : 0<K)
    (h : ∀ j : ℕ, -1 ≤ B+L*(t+K*j) ∧ B+L*(t+K*j) ≤ 1) :
    L=0 := by
  have aux (b l : ℝ) (hh : ∀ j : ℕ, b+l*(t+K*j) ≤ 1) : l ≤ 0 := by
    by_contra! hpos
    obtain ⟨n,hn⟩ := exists_nat_gt ((1-b)/(l*K))
    have hq := (div_lt_iff₀ (by positivity : 0<l*K)).mp hn
    linarith [hh n, mul_pos hpos ht]
  have hp := aux B L (fun j => (h j).2)
  have hn := aux (-B) (-L) (fun j => by linarith [(h j).1])
  linarith

theorem tune (u a w A b : ℝ) (hu : 0<u) (ha : 0<a)
    (h : u*a/2*(w+A+b)=0) : w= -(A+b) := by
  have h1 := (mul_eq_zero.mp h).resolve_left (by positivity)
  linarith

theorem shift (T b A w x : ℝ) :
    T*(w+(A+b*(1-x)))=T*(w+A+b)-b*T*x := by ring

theorem support (a b u : ℝ) (ha : 0<a) (hb : 0<b) (hu : 0<u) :
    0<u*a*b/2 := by positivity

theorem single (a b c d e k : ℝ)
    (p : a+b=d+e+k) (q : a-b=d-e+k)
    (r : a+c=d) (s : a-c=d) : k=0 := by linarith

theorem mix (p q L Z w : ℝ) :
    w*(p*(L+Z*p))+(1-w)*(q*(L+Z*q))-
      (w*p+(1-w)*q)*(L+Z*(w*p+(1-w)*q))
      =Z*w*(1-w)*(p-q)^2 := by ring

theorem obstruction (p q w Z : ℝ) (pq : p≠q) (hw : 0<w) (hu : w<1)
    (hZ : 0<Z) : 0<Z*w*(1-w)*(p-q)^2 := by
  have hn : p-q≠0 := sub_ne_zero.mpr pq
  have ha : 0<1-w := by linarith
  positivity

theorem meanRelation (n d x y : ℝ) (hd : d≠0) (hx : x=n*d) (hy : y=n/d) :
    x*y=n^2 := by rw [hx,hy];field_simp;ring

theorem identity (a b x y : ℝ) (h : a^2-b^2=1) (q : x^2+y^2=1) :
    (a*x-b)^2+y^2=(a-b*x)^2 := by
  linear_combination (x^2-1)*h+q

theorem strain (u a b : ℝ) (h : u*a*b≠0) :
    u*a*b ≠ -(u*a*b) := by intro e;apply h;linarith

theorem rescaling (a b k : ℝ) (h : k ≠ 0) : a*k*(b/k)=a*b := by field_simp;ring
end Stress
#print axioms Stress.pressure
#print axioms Stress.wind
#print axioms Stress.tune
#print axioms Stress.shift
#print axioms Stress.support
#print axioms Stress.single
#print axioms Stress.mix
#print axioms Stress.obstruction
#print axioms Stress.meanRelation
#print axioms Stress.identity
#print axioms Stress.strain
#print axioms Stress.rescaling
