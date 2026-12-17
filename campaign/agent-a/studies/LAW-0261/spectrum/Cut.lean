import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

namespace Cut

theorem minimum (q m x y A : ℝ) (hm : 0<m) (hx : 0<x) (hy : 0<y)
    (hs : q^2=m^2+2*m*(x+y)+2*A) (ha : A ≤ 2*x*y) : q-m ≤ x+y := by
  by_contra! h
  have t : 0 < (q-m-x-y)*(q+m+x+y) :=
    mul_pos (by linarith) (by linarith)
  nlinarith [sq_nonneg (x-y)]

theorem attain (q m : ℝ) :
    q^2=m^2+2*m*((q-m)/2+(q-m)/2)+2*(2*((q-m)/2)*((q-m)/2)) := by ring

theorem cost (q m : ℝ) : q^2-m^2-2*m*(q-m)=(q-m)^2 := by ring

theorem transverse (A B ia ib : ℝ) (a : A*ia=1) (b : B*ib=1) :
    A*ia-B*ib=0 := by rw [a,b];ring

theorem gram (m x y A L : ℝ) :
    2*A*(A+m*x+L^2)*(A+m*y)-A^2*(m^2+2*m*(x+y)+2*A+L^2)-L^2*(A+m*y)^2
    =m^2*(A*(2*x*y-A)-L^2*y^2) := by ring

-- Scalar, mixed and two gamma-matrix terms after clearing A² B².
theorem spin (A B C S L : ℝ) :
    2*C*(2*A*B*C-A^2*S-B^2*L^2)+2*(B-A)*(2*A*B*C-A^2*S-B^2*L^2)+2*(B-A)^2*A*B =
    2*(C+B-A)*(2*A*B*C-A^2*S-B^2*L^2)+2*(B-A)^2*A*B := by ring

theorem positive (m y A B s z : ℝ) (hm : 0<m) (hy : 0<y) (ha : 0<A) (hb : 0<B)
    (hs : 0<s) (hz : 0≤z) : 0<s*m^2*z+2*(m*y)^2*A*B := by positivity

theorem thermal (d g r : ℝ) :
    (d*g)-(r*d*g)=d*g*(1-r) := by ring

theorem kms (d g r z : ℝ) (hz : z*(1-r)=r) :
    d*g*z = r*d*g*(1+z) := by linear_combination d*g*hz

theorem poleDefeat (D H D₀ H₀ Γ V : ℝ) (hH : 0<H₀) (hΓ : 0≤Γ)
    (a : D*H₀≤D₀*H) (b : Γ*D₀<4*V*H₀) (hp : 0<H) :
    Γ*D<4*V*H := by
  have hx := mul_le_mul_of_nonneg_left a hΓ
  have hy := mul_lt_mul_of_pos_right b hp
  by_contra! hn
  have hz := mul_le_mul_of_nonneg_right hn hH.le
  linarith

theorem capacity (r w z : ℝ) (hr' : r≤1)
    (hw : 0≤w) (hz : 0≤z) : r-w-z ≤ r*(1-w-z) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hr') (add_nonneg hw hz)]

theorem slab (a b n g : ℝ) (hg : 0<g) (h : n*g ≤ b-a) :
    n≤(b-a)/g := (le_div_iff₀ hg).mpr h

end Cut
#print axioms Cut.minimum
#print axioms Cut.attain
#print axioms Cut.cost
#print axioms Cut.transverse
#print axioms Cut.gram
#print axioms Cut.spin
#print axioms Cut.positive
#print axioms Cut.thermal
#print axioms Cut.kms
#print axioms Cut.poleDefeat
#print axioms Cut.capacity
#print axioms Cut.slab
