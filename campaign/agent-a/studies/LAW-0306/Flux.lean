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
theorem link (n b : ℤ) : (n+1)^2+(b-(2*n+1))=n^2+b := by ring
theorem lap (n b q : ℤ) : (n+q)^2+(b-(2*n*q+q^2))=n^2+b := by ring
theorem enough (n b q M : ℤ) (h : n^2+b=M) :
    0≤b-(2*n*q+q^2) ↔ (n+q)^2≤M := by
  constructor <;> intro p <;> nlinarith
theorem reverseHop (n b : ℤ) : b-(2*n+1)+(2*(n+1)-1)=b := by ring
theorem gauss (left edge right : ℤ) :
    (edge+1-left)-(edge-left)=1 ∧ (right-(edge+1))-(right-edge) = -1 := by
  constructor <;> ring
theorem noWrap (K : ℤ) : K+1≠-K := by omega
theorem splitEnergy (n b M : ℤ) (h : n^2+b=M) (s t : ℤ) :
    s*n^2+t*b=t*M+(s-t)*n^2 := by rw [← h]; ring
theorem localCost (x y a b : ℝ) (ha : 0<a) (hb : 0<b) :
    2*(x*y) ≤ (b/a)*x^2+(a/b)*y^2 := by
  field_simp
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (b*x-a*y)]
-- Weighted path or forest with a positive certificate on incident edges.
theorem radius {E V : Type} [Fintype E] [Fintype V] (s t : E → V)
    (x w : V → ℝ) (h : ∀ i, 0 < w i) (v : ℝ)
    (budget : ∑ e, (w (t e)/w (s e)*x (s e)^2+w (s e)/w (t e)*x (t e)^2)
        ≤ 2*v*(∑ i, x i^2)) :
    (∑ e, x (s e)*x (t e)) ≤ v*(∑ i, x i^2) := by
  have q := sum_le_sum (s := (univ : Finset E))
      (fun i _ => localCost (x (s i)) (x (t i)) _ _ (h (s i)) (h (t i)))
  rw [← mul_sum] at q
  linarith
theorem ellipse (a b x y : ℝ) :
    (a^2+b^2)*(x^2+y^2) - (a*x+b*y)^2=(a*y-b*x)^2 := by ring
theorem optimum (v x y : ℝ) (h : x^2+y^2=1) : (x+v*y)^2≤1+v^2 := by
  nlinarith [ellipse 1 v x y,congrArg (fun t : ℝ => v^2*t) h,sq_nonneg (y-v*x)]
theorem click (e t : ℝ) (h : 0<e) :
    2*e^2*t+2*(1-e)^2>2 ↔ 2<e*(1+t) := by
  have z : 2*e^2*t+2*(1-e)^2-2=2*e*(e*(1+t)-2) := by ring
  change 2<2*e^2*t+2*(1-e)^2 ↔ _
  rw [← sub_pos, z, mul_pos_iff_of_pos_left (by positivity : 0<2*e), sub_pos]
theorem efficiency (e t v : ℝ) (p : 0<e) (q : e≤1) (r : 0≤t)
    (h : t^2=1+v^2) : 2<e*(1+t) ↔ 4*(1-e)<e^2*v^2 := by
  have a : (e*t)^2=e^2+e^2*v^2 := by rw [mul_pow,h]; ring
  have b : 0≤e*t := mul_nonneg p.le r
  constructor <;> intro k <;> nlinarith [show 0<(2-e)+e*t by linarith]
theorem twoMass (a b p : ℝ) :
    a+(b-a)*p=(1-p)*a+p*b := by ring
theorem gap (p v x y δ : ℝ) (h : v-δ≤x) (m : x≤p*v+(1-p)*y)
    (t : y<v) : 1-p≤δ/(v-y) := by
  rw [le_div_iff₀ (by linarith : 0<v-y)]; nlinarith
theorem workPlus (n : ℝ) : (n+1)^2-n^2=2*n+1 := by ring
theorem workMinus (n : ℝ) : (n-1)^2-n^2=1-2*n := by ring
theorem workMean (k p q mu : ℝ) :
    ((1+2*mu-(2*k+1)*p)+(1-2*mu-(2*k+1)*q))/2=1-(2*k+1)*((p+q)/2) := by ring
theorem pathSquare (a c : ℝ) : (a+c)^2= a^2+c^2+2*a*c := by ring
theorem transfer (k v p g : ℝ) (wave : (k+1)*p=1-v^2)
    (second : 4*v^2=2*g+2-2*p) : 1-(2*k+1)*p=g := by nlinarith
theorem robust (k a p g : ℝ) (h : 4*a=2*g+2-2*p) :
    1-(2*k+1)*p-g=2*(1-a-(k+1)*p) := by linarith
theorem sameWork (n m b : ℤ) (h : n^2+b=m^2+b) :
    n=m ∨ n= -m := by
  have p : (n-m)*(n+m)=0 := by nlinarith
  rcases mul_eq_zero.mp p with t|t <;> omega
theorem oddGap (n q b : ℤ) (p : Odd q) :
    (n+q)^2+b≠n^2+b := by
  intro h
  rcases p with ⟨w,t⟩
  rcases sameWork _ _ _ h with m|m <;> omega
theorem doublet (a b : ℝ) : (a+b)^2≤2*(a^2+b^2) := by nlinarith [sq_nonneg (a-b)]
theorem frequency (n m q : ℤ) (p : 0<q)
    (h : 2*n*q+q^2=2*m*q+q^2) : n=m := by
  have e : (n-m)*q=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right p.ne')
theorem gridUnique (j k g : ℤ) (p : 0≤j) (q : j<g) (r : 0≤k) (s : k<g)
    (h : j%g=k%g) : j=k := by rwa [Int.emod_eq_of_lt p q, Int.emod_eq_of_lt r s] at h
theorem redshift (a b e t : ℝ) :
    a*e*t-b*e*t=(a-b)*e*t := by ring
theorem curvature (m n x y r s : ℝ) (h : m+x*r=n+y*r) (k : m+x*s=n+y*s)
    (u : r≠s) : x=y := by
  have t : (x-y)*(r-s)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp t).resolve_right (sub_ne_zero.mpr u))
theorem scale (e t a : ℝ) (h : 0<a) : (e/a)*(a*t)=e*t := by field_simp; ring
end Flux
#print axioms Flux.link
#print axioms Flux.lap
#print axioms Flux.enough
#print axioms Flux.reverseHop
#print axioms Flux.gauss
#print axioms Flux.noWrap
#print axioms Flux.splitEnergy
#print axioms Flux.localCost
#print axioms Flux.radius
#print axioms Flux.ellipse
#print axioms Flux.optimum
#print axioms Flux.click
#print axioms Flux.efficiency
#print axioms Flux.twoMass
#print axioms Flux.gap
#print axioms Flux.workPlus
#print axioms Flux.workMinus
#print axioms Flux.workMean
#print axioms Flux.pathSquare
#print axioms Flux.transfer
#print axioms Flux.robust
#print axioms Flux.sameWork
#print axioms Flux.oddGap
#print axioms Flux.doublet
#print axioms Flux.frequency
#print axioms Flux.gridUnique
#print axioms Flux.redshift
#print axioms Flux.curvature
#print axioms Flux.scale
