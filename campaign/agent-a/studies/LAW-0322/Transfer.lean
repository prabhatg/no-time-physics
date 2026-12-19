import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
open Finset

namespace Wire
-- Aggregate all nonempty internal chains in a module into its real weight.
-- Incoming partial paths at each node include the direct path, of weight 1.
def left (a b c d e f : ℝ) : ℝ :=
  let y := (1+a)*b
  let z := (1+a+d)*e
  1+a+y+(1+a+y)*c+d+z+(1+a+y+d+z)*f
def right (a b c d e f : ℝ) : ℝ :=
  let y := (1+a)*b
  let z := (1+a+y)*e
  1+a+y+(1+a+d)*c+d+z+(1+a+y+d+z)*f

theorem leftChain (t : ℝ) :
    left t t t t t t = 1+6*t+9*t^2+4*t^3 := by unfold left; ring
theorem rightChain (t : ℝ) :
    right t t t t t t = 1+6*t+9*t^2+4*t^3+t^4 := by unfold right; ring
theorem heterogeneous (a b c d e f : ℝ) :
    right a b c d e f - left a b c d e f =
    ((1+a)*b-d)*((1+f)*e-c) := by unfold right left; ring
theorem transmission (t : ℝ) :
    right t t t t t t/2-left t t t t t t/2=t^4/2 := by
  rw [leftChain,rightChain];ring
theorem signal (p t : ℝ) (hp : 0 < p) (ht : t ≠ 0) :
    0 < ((1-p)*(left t t t t t t/2)+p*(right t t t t t t/2))-left t t t t t t/2 := by
  have h : 0 < t^4 := by
    rw [show t^4=(t^2)^2 by ring]
    exact sq_pos_of_ne_zero (pow_ne_zero 2 ht)
  rw [leftChain,rightChain]
  nlinarith only [mul_pos hp h]
theorem refine (m h r d : ℝ) (hr : r ≠ 0) (hd : d ≠ 0) :
    (r*h*(-m^2/(2*(r*d))))^4/2 = (h*(-m^2/(2*d)))^4/2 := by
  have a : r*h*(-m^2/(2*(r*d)))=h*(-m^2/(2*d)) := by field_simp;ring
  rw [a]
-- For compulsory outer antichains the interval histogram gains
-- one entry per outer event for each inner past/future degree.
theorem exterior {ι : Type} [Fintype ι]
    (p q p' q' : ι → ℕ) (hp : ∀ i,p i=p' i) (hq : ∀ i,q i=q' i)
    (w : ℕ → ℝ) (l r a b : ℝ) (h : a=b) :
    a+l*(∑ i,w (p i))+r*(∑ i,w (q i)) =
    b+l*(∑ i,w (p' i))+r*(∑ i,w (q' i)) := by
  rw [funext hp,funext hq,h]

theorem pairs (n d : ℝ) :
    ((n+d)*(n+d-1)+(n-d)*(n-d-1))/2 - n*(n-1)=d^2 := by ring
theorem action (f : ℕ → ℝ) :
    6*f 0+2*f 1+f 2 = f 2+f 0+f 0+f 1+f 0+f 0+f 0+f 1+f 0 := by ring
theorem mratio (z : ℝ) : (4*z)^4/2=256*(z^4/2) := by ring
end Wire
#print axioms Wire.leftChain
#print axioms Wire.rightChain
#print axioms Wire.heterogeneous
#print axioms Wire.transmission
#print axioms Wire.signal
#print axioms Wire.refine
#print axioms Wire.exterior
#print axioms Wire.pairs
#print axioms Wire.action
#print axioms Wire.mratio
