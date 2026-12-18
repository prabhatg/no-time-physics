import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Memory
open Finset
theorem hop (n b s : ℤ) : (n+s)^2+(b-(2*s*n+s^2))=n^2+b := by ring
theorem gauss (l n r s : ℤ) :
    (n+s-l)-(n-l)=s ∧ (r-(n+s))-(r-n)= -s := by constructor <;> ring
theorem reverse (n s : ℤ) :
    (2*s*n+s^2)+(2*(-s)*(n+s)+(-s)^2)=0 := by ring
theorem cell (u v j L : ℤ) :
    (L-j)*u+j*v=L*u+j*(v-u) := by ring
theorem feasible (u v j L m : ℤ) (a : u≤m) (b : v≤m) (c : 0≤j) (d : j≤L) :
    (L-j)*u+j*v≤L*m := by
  nlinarith [mul_le_mul_of_nonneg_left a (sub_nonneg.mpr d),mul_le_mul_of_nonneg_left b c]
theorem endpoint (n k c t : ℤ) (h : n= -k) (a : 0≤t) (b : t≤c) (p : c≤2*k) :
    (n+t)^2≤k^2 := by
  rw [h]
  nlinarith [mul_nonneg a (show 0≤2*k-t by omega)]
theorem twoRoutes (a b : ℤ) : -1+a+b+(1-a)+(1-b)=1 := by ring
theorem restore (n c : ℤ) : n+c-c=n := by ring
theorem common (x b M t : ℝ) (h : x+b=M) : t*x+t*b=t*M := by rw [← h];ring
theorem differential (x b M t s : ℝ) (h : x+b=M) :
    t*x+s*b=s*M+(t-s)*x := by rw [← h];ring
theorem area (n a b : ℤ) :
    (n+a+b)^2-(n+a)^2-(n+b)^2+n^2=2*a*b := by ring
theorem linear (n a b r u : ℤ) :
    (r*(n+a+b)+u)-(r*(n+a)+u)-(r*(n+b)+u)+(r*n+u)=0 := by ring
theorem kickParity (n : ℤ) : (n+2)^2=n^2+4*(n+1) := by ring
theorem chargeSign (s : ℝ) (h : s^2=1) : s=1 ∨ s= -1 := by
  have m : (s-1)*(s+1)=0 := by nlinarith
  rcases mul_eq_zero.mp m with u|u
  · left;linarith
  · right;linarith
theorem refinement (x y : ℝ) (h : x^2-y^2= -1) (k : 2*x*y=0) :
    x=0 ∧ (y=1 ∨ y= -1) := by
  have m : x*y=0 := by linarith
  rcases mul_eq_zero.mp m with u|u
  · exact ⟨u,chargeSign y (by rw [u] at h; linarith)⟩
  · rw [u] at h; nlinarith [sq_nonneg x]
theorem invariant (a b c d x y z w : ℝ) :
    (x*z*a)*(y*w*d)-(x*w*b)*(y*z*c)=x*y*z*w*(a*d-b*c) := by ring
-- Principal minor of the partial transpose in the count-only tag model.
theorem minor (x y u v : ℝ) :
    1-(x^2+y^2)-(u^2+v^2)-1+2*(x*u+y*v)= -((x-u)^2+(y-v)^2) := by ring
theorem necessary (x y u v : ℝ)
    (h : 0≤1-(x^2+y^2)-(u^2+v^2)-1+2*(x*u+y*v)) : x=u ∧ y=v := by
  rw [minor] at h
  constructor <;> nlinarith [sq_nonneg (x-u),sq_nonneg (y-v)]
theorem tag (x y d : ℝ) (h : x^2+y^2+d^2=1) : y^2+d^2≤1 := by nlinarith [sq_nonneg x]
theorem ellipse (x y v : ℝ) (h : x^2+y^2=1) :
    (x+v*y)^2≤1+v^2 := by
  nlinarith [sq_nonneg (v*x-y),congrArg (fun t => v^2*t) h]
theorem loss (e t : ℝ) (h : 0<e) :
    2<2*e^2*t+2*(1-e)^2 ↔ 2<e*(1+t) := by
  have a : 2*e^2*t+2*(1-e)^2-2=2*e*(e*(1+t)-2) := by ring
  rw [←sub_pos,a,mul_pos_iff_of_pos_left (by positivity : 0<2*e),sub_pos]
theorem mix (s x y : ℝ) (h : 0≤s) (g : s≤1) (a : x≤2) (b : y≤2) :
    s*x+(1-s)*y≤2 := by nlinarith
theorem pairPenalty (d r v : ℝ) : (d-r)*2*v+r*2=2*d*v-(2*v-2)*r := by ring
theorem erasure (d r v e : ℝ) :
    e^2*((d-r)*2*v+r*2)+4*e*(1-e)*r+2*d*(1-e)^2=
    (d-r)*(2*v*e^2+2*(1-e)^2)+2*r := by ring
theorem disjoint (a b : ℤ) (x : a=0 ∨ b=0) : 2*a*b=0 := by
  rcases x with h|h <;> rw [h] <;> ring
theorem overlap {ι : Type} [Fintype ι] (n a b : ι → ℤ) :
   (∑ i, ((n i+a i+b i)^2-(n i+a i)^2-(n i+b i)^2+(n i)^2)) =
   2*∑ i, a i*b i := by
  rw [mul_sum]
  exact sum_congr rfl (fun i _ => by rw [area];ring)
theorem xorStep (k p q a b : ℤ) (h : k=p+q-2*a) :
    2*k*b=2*p*b+2*q*b-4*(a*b) := by rw [h];ring
theorem label (k r : ℤ) : 2*(k+2*r)=2*k+4*r := by ring
theorem schedule (A B : Type) (f : A → A) (g : B → B) (a : A) (b : B) :
    Prod.map f id (Prod.map id g (a,b))=Prod.map id g (Prod.map f id (a,b)) := by rfl
theorem earlier {X Y : Type} [Fintype Y] (u : X → Y → ℝ)
    (h : ∀ x, ∑ y, u x y=1) (p : X → ℝ) (x : X) :
    ∑ y, p x*u x y=p x := by rw [←mul_sum,h,mul_one]
theorem scale (x a t : ℝ) (h : 0<a) : (x/a)*(a*t)=x*t := by field_simp;ring
theorem monopole (x r : ℝ) : x*r+(-x)*r=0 := by ring
end Memory
#print axioms Memory.hop
#print axioms Memory.gauss
#print axioms Memory.reverse
#print axioms Memory.cell
#print axioms Memory.feasible
#print axioms Memory.endpoint
#print axioms Memory.twoRoutes
#print axioms Memory.restore
#print axioms Memory.common
#print axioms Memory.differential
#print axioms Memory.area
#print axioms Memory.linear
#print axioms Memory.kickParity
#print axioms Memory.chargeSign
#print axioms Memory.refinement
#print axioms Memory.invariant
#print axioms Memory.minor
#print axioms Memory.necessary
#print axioms Memory.tag
#print axioms Memory.ellipse
#print axioms Memory.loss
#print axioms Memory.mix
#print axioms Memory.pairPenalty
#print axioms Memory.erasure
#print axioms Memory.disjoint
#print axioms Memory.overlap
#print axioms Memory.xorStep
#print axioms Memory.label
#print axioms Memory.schedule
#print axioms Memory.earlier
#print axioms Memory.scale
#print axioms Memory.monopole
