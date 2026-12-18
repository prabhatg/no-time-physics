import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Observer

-- Each paired residue class has the same complete weighted norm list.
theorem lift (x y e a k : ℤ) (he : e*e=1)
    (r : y=e*x+12*a) :
    (y+12*(e*k-a))^2 = (x+12*k)^2 := by
  rw [r]
  have h : e^2 = 1 := by rw [sq, he]
  calc
    _ = (e*(x+12*k))^2 := by ring
    _ = _ := by rw [mul_pow,h,one_mul]
theorem invertLift (e a k : ℤ) (he : e*e=1) :
    e*((e*k-a)+a)=k ∧ e*(e*(k+a))-a=k := by
  rw [sub_add_cancel, ← mul_assoc, he, one_mul, ← mul_assoc, he, one_mul, add_sub_cancel_right]
  exact ⟨rfl,rfl⟩

theorem between (a b w : Fin 4 → ℤ) :
    (∑ i, w i*(a i+b i)^2) = (∑ i, w i*a i^2)+(∑ i, w i*b i^2)+2*(∑ i, w i*a i*b i) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem thermalSwap (a b x y : ℝ) :
    (x*a)^2+(y*b)^2 = (y*b)^2+(x*a)^2 := add_comm _ _

-- F²L²=H²(L²+π²). Here L denotes m times the circumference.
theorem length (f h x p : ℝ) (disp : f^2*x^2=h^2*(x^2+p^2)) :
    (f^2-h^2)*x^2=(h*p)^2 := by
  rw [sub_mul,disp]
  ring

theorem tagged (f h x y p : ℝ) (hx : 0 < x) (hy : 0 < y) (gap : h^2<f^2)
    (dx : f^2*x^2=h^2*(x^2+p^2))
    (dy : f^2*y^2=h^2*(y^2+p^2)) : x=y := by
  have hxy := (length f h x p dx).trans (length f h y p dy).symm
  have h1 := mul_left_cancel₀ (sub_pos.mpr gap).ne' hxy
  have h2 : (x+y)*(x-y)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h2).resolve_left (add_pos hx hy).ne')

theorem odd (f g h x p : ℝ) (hx : 0 < x)
    (df : f^2*x^2=h^2*(x^2+p^2))
    (dg : g^2*x^2=h^2*(x^2+(3*p)^2)) :
    g^2=9*f^2-8*h^2 := by
  apply mul_right_cancel₀ (pow_ne_zero 2 hx.ne')
  rw [dg,sub_mul,mul_assoc 9,df]
  ring

theorem rescale (t x m r : ℝ) (hr : r ≠ 0) :
    (m/r)*(r*t) = m*t ∧ (m/r)*(r*x)=m*x := by
  simp only [← mul_assoc,div_mul_cancel₀ m hr,and_self]

#print axioms lift
#print axioms invertLift
#print axioms between
#print axioms thermalSwap
#print axioms length
#print axioms tagged
#print axioms odd
#print axioms rescale
end Observer
