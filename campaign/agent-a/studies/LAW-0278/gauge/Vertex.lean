import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
namespace Vertex
-- Three projected coordinates for the Maxwell momentum recoil triangle.
theorem minor (z m u v w : ℝ) :
    z*((-m)*w-(-m)*v) - z*(m*w-(-m)*u) + z*(m*v-(-m)*u)
    = 2*z*m*(v-w) := by ring
theorem gram (A B C : ℝ) :
    1+2*A*B*C-A^2-B^2-C^2 =
    (1-A^2)*(1-B^2)-(C-A*B)^2 := by ring
theorem noAlias (A B C D z m t : ℝ)
    (h : D=1+2*A*B*C-A^2-B^2-C^2)
    (hl : 4*z*m*t ≤ D) (hz : 0<z) (hm : 0<m) (ht : 0<t) :
    (C-A*B)^2 < (1-A^2)*(1-B^2) := by
  have hpos : 0<4*z*m*t := by positivity
  rw [gram] at h
  linarith
-- Current conservation after combining the imaginary part of two neighboring links.
theorem divergence (x y a b c d α β : ℝ)
    (h : a-c=α*x) (k : b-d=α*y) :
    (x*b-y*a)*β-(x*d-y*c)*β=0 := by
  rw [show a=α*x+c by linarith, show b=α*y+d by linarith]
  ring
-- Half sum and difference sine products in one component.
theorem ward (s c t d : ℝ) (hs : s^2+c^2=1) (ht : t^2+d^2=1) :
    (s*d-c*t)*(s*d+c*t)=s^2-t^2 := by
  have hc : c^2=1-s^2 := by linarith
  have hd : d^2=1-t^2 := by linarith
  calc
    _ = s^2*d^2-c^2*t^2 := by ring
    _ = _ := by rw [hc,hd];ring
theorem stableFilter (s x : ℝ) (hs : 0<s) (hs' : s<1) (hx : 0<x) (hx' : x≤3) :
    0 < (1-s*x/3)*x ∧ (1-s*x/3)*x < 4 := by
  have hl : 0 < 1-s*x/3 := by nlinarith
  constructor
  · exact mul_pos hl hx
  · nlinarith [mul_pos hs (sq_pos_of_pos hx)]
end Vertex
#print axioms Vertex.minor
#print axioms Vertex.gram
#print axioms Vertex.noAlias
#print axioms Vertex.divergence
#print axioms Vertex.ward
#print axioms Vertex.stableFilter
