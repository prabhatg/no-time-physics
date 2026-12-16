import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
noncomputable section
namespace Trace
inductive Pair where
 | direct | exchange | traces | longitudinal
def reduce : Pair → ℝ × ℝ
 | .direct | .exchange => (1,0)
 | .traces => (0,1)
 | .longitudinal => (0,0)
def value (u v a b l : ℝ) : Pair → ℝ
 | .direct => u
 | .exchange => v
 | .traces => a*b
 | .longitudinal => l
def kernel (u v a b l : ℝ) : List (Pair × ℝ) → ℝ
 | [] => 0
 | (p,c)::ps => c*value u v a b l p + kernel u v a b l ps
def coeff : List (Pair × ℝ) → ℝ × ℝ
 | [] => (0,0)
 | (p,c)::ps => (c*(reduce p).1+(coeff ps).1,c*(reduce p).2+(coeff ps).2)
theorem two (xs : List (Pair × ℝ)) (u a b : ℝ) :
 kernel u u a b 0 xs = (coeff xs).1*u+(coeff xs).2*(a*b) := by
 induction xs with
 | nil => simp [kernel,coeff]
 | cons x xs ih =>
   rcases x with ⟨p,c⟩
   cases p <;> simp only [kernel,value,coeff,reduce,ih] <;> ring
def m0 (v : ℝ) := 1-(1-v^2)/2
def m2 (v : ℝ) := 1-(1-v^2)/3
def sc (v : ℝ) := 1-v^2
theorem dependent (v : ℝ) : m2 v=m0 v + sc v/6 := by
 unfold m2 m0 sc
 ring
theorem independent (u v : ℝ) (h : u^2 ≠ v^2) :
 m0 u * sc v - m0 v * sc u ≠ 0 := by
 unfold m0 sc
 intro hz
 apply h
 linarith
theorem blind (a b c t v : ℝ) :
 (a-t)*m0 v+(b+t)*m2 v+(c-t/6)*sc v = a*m0 v+b*m2 v+c*sc v := by
 rw [dependent]
 ring
theorem lens (a b : ℝ) : 4*a-3*(2*(a+b))= -2*(a+3*b) := by ring
theorem nullAverage (d x y z a b c : ℝ) :
 3*((d+x+2*a+(d+x-2*a)+(d+y+2*b)+(d+y-2*b)+(d+z+2*c)+(d+z-2*c))/6)-4*d =
 -d+x+y+z := by ring
theorem graph (a b c u v : ℝ) (ha : u*a=0) (hb : v*b=0)
 (hu : u ≠ 0) (hv : v ≠ 0) : c+a-b=c := by
 rw [(mul_eq_zero.mp ha).resolve_left hu,(mul_eq_zero.mp hb).resolve_left hv]
 ring
theorem leaf (x dx y dy n : ℝ) (hy : y ≠ 0) (hn : n ≠ 0) (h : n=y+dy) :
 4*x/y^2+(dx*y-2*x*dy)/(y^2*n)=(4*x+dx+2*x*dy/y)/(y*n) := by
 field_simp
 rw [h]
 ring
theorem slope (k f : ℝ) :
 k*(2-k)*((1-f)-((1-f)^2+f^2))= k*(2-k)*f*(1-2*f) := by ring
theorem hubTrace (x y z w : ℝ) :
 3*(x+y+z+w-4)+(x+y+z+w-4*x*y*z*w)=4*(x+y+z+w-3-x*y*z*w) := by ring
#print axioms two
#print axioms dependent
#print axioms independent
#print axioms blind
#print axioms lens
#print axioms nullAverage
#print axioms graph
#print axioms leaf
#print axioms slope
#print axioms hubTrace
end Trace
