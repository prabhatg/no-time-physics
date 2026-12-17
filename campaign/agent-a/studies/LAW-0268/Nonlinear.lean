import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Nonlinear

-- Jacobi frame F=[[v,w],[a,b]] at zero spectral parameter.
-- Differentiate the periodicity condition, then conjugate the endpoint frame.
theorem endFrame (v w a b T : ℝ) (det : v*b-a*w=1) :
    b*v-w*a=1 ∧ b*(w-T*v)-w*(b-T*a) = -T ∧
    -a*v+v*a=0 ∧ -a*(w-T*v)+v*(b-T*a)=1 := by
  constructor
  · linear_combination det
  refine ⟨?_, by ring, ?_⟩
  · linear_combination -T*det
  · linear_combination det

-- F C = B F, B has sole entry -1 at (2,1)
theorem insertion (v w a b : ℝ) (det : v*b-a*w=1) :
    v*(w*v)+w*(-v^2)=0 ∧ v*w^2+w*(-v*w)=0 ∧
    a*(w*v)+b*(-v^2) = -v ∧ a*w^2+b*(-v*w) = -w := by
  refine ⟨by ring,by ring,?_,?_⟩
  · linear_combination -v*det
  · linear_combination -w*det

-- Local Jacobi equation for F R where R' = C and F' = A F.
theorem variation (v w a b c z j k : ℝ) (det : v*b-a*w=1) :
    (a*j+b*k + v*(w*v*z)+w*(-v^2*z)=a*j+b*k) ∧
    (-c*v*j-c*w*k + a*(w*v*z)+b*(-v^2*z)= -c*(v*j+w*k)-v*z) := by
  constructor
  · ring
  · linear_combination -v*z*det

-- Definition of a local first-order expansion with uniform quadratic remainder.
def Taylor (f : ℝ → ℝ) (m d : ℝ) :=
  ∃ C : ℝ, 0 < C ∧ ∀ x : ℝ, -1 < x → x < 1 →
    |f x - (m + x*d)| ≤ C*x^2

-- Duhamel supplies diagonal Taylor expansions. I = integral v², J = integral v w.
theorem traceDerivative (f g : ℝ → ℝ) (T I J : ℝ)
    (left : Taylor f 1 (J- T*(-I))) (right : Taylor g 1 (-J))
    (period : 0<T) (motion : 0<I) :
    Taylor (fun x => f x + g x) 2 (T*I) ∧ 0 < T*I := by
  obtain ⟨c,hc,h⟩ := left
  obtain ⟨d,hd,k⟩ := right
  refine ⟨⟨c+d, by positivity, ?_⟩, by positivity⟩
  intro x l r
  dsimp
  have A := abs_le.mp (h x l r)
  have B := abs_le.mp (k x l r)
  apply abs_le.mpr
  constructor <;> linarith only [A.1,A.2,B.1,B.2]

theorem unstable (f : ℝ → ℝ) (d : ℝ) (h : Taylor f 2 d) (hd : 0<d) :
    ∃ r : ℝ, 0<r ∧ ∀ x : ℝ, 0<x → x<r → 2<f x := by
  obtain ⟨c,hc,k⟩ := h
  refine ⟨min 1 (d/c),lt_min zero_lt_one (by positivity),?_⟩
  intro x hx hr
  obtain ⟨h1,h2⟩ := lt_min_iff.mp hr
  have b := (abs_le.mp (k x (by linarith) h1)).1
  nlinarith [mul_lt_mul_of_pos_left ((lt_div_iff₀ hc).mp h2) hx]

theorem taylor8 (x : ℝ) :
    (1-(1+x)^4)^2 = 16*x^2+48*x^3+68*x^4+56*x^5+28*x^6+8*x^7+x^8 := by ring

theorem oscillon (s f : ℝ) (h : 0<s) (k : 0<f) :
    1632*s/f^4-5*(288*s/f^3)^2/(3*(32*s/f^2)) = -2688*s/f^4 ∧
    -2688*s/f^4 < 0 := by
  constructor
  · field_simp
    ring
  · apply div_neg_of_neg_of_pos
    · linarith
    · positivity

theorem trace (K D r4 r8 dU H U : ℝ)
    (eom : K-D = 4*(r8-r4)+16*dU+48*H*U) :
    (K+D+1-2*r4+r8)-3*(K-D/3-(1-2*r4+r8)) =
    4*(1-r8)-32*dU-96*H*U := by linear_combination -2*eom

-- Null phase wave and forcing by crossing waves.
theorem crossing (l r : ℝ) : (l+r)^2 - (l-r)^2 = 4*l*r := by ring
theorem radiation (K : ℝ) : 3*(K-K/3)=K+K := by ring

-- Real and imaginary parts of i psi' = S psi, real symmetric S.
theorem lightfront (a b c x y u v : ℝ) :
    x*(a*u+b*v)+y*(b*u+c*v)-u*(a*x+b*y)-v*(b*x+c*y)=0 := by ring

-- Scale-free observation map (cycle count, crest count) and independent dilations.
theorem records (t l T L a b : ℝ) (ht : 0<T) (hl : 0<L) (ha : 0<a) (hb : 0<b) :
    a*t/(a*T)=t/T ∧ b*l/(b*L)=l/L := by
  constructor <;> field_simp <;> ring

end Nonlinear

namespace Nonlinear

-- Separate the projection onto one persistent direction from bending.
theorem splitTrace (r x : ℝ) :
    1-r^8 + 2*x*(r^6-r^2) + 2*(r-x)*(r^6-r^2) =
    (r-1)^2*(1+r+r^2+r^3)*(1+r+r^2-r^3) := by ring

theorem pressureGap (r : ℝ) (lo : 0≤r) (hi : r≤3/2) :
    (11/65)*(1-r^4)^2 ≤ 1-r^8+2*r*(r^6-r^2) := by
  have h : 0 ≤ (r-1)^2*(1+r+r^2+r^3)*(3/2-r)*(76*r^2+60*r+36) := by
    have hh : 0 ≤ 3/2-r := sub_nonneg.mpr hi
    positivity
  linear_combination h/65

theorem averagedGap (e p V R X bend : ℝ) (vir : e-3*p=4*R)
    (mean : X=0) (bound : (11/65)*V ≤ R+2*X+2*bend) :
    (44/65)*V-8*bend ≤ e-3*p := by linarith

end Nonlinear
#print axioms Nonlinear.endFrame
#print axioms Nonlinear.insertion
#print axioms Nonlinear.variation
#print axioms Nonlinear.traceDerivative
#print axioms Nonlinear.unstable
#print axioms Nonlinear.taylor8
#print axioms Nonlinear.oscillon
#print axioms Nonlinear.trace
#print axioms Nonlinear.crossing
#print axioms Nonlinear.radiation
#print axioms Nonlinear.lightfront
#print axioms Nonlinear.records
#print axioms Nonlinear.splitTrace
#print axioms Nonlinear.pressureGap
#print axioms Nonlinear.averagedGap
