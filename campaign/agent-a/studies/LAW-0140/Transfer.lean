import Std
open Std.Internal
namespace Transfer
set_option maxHeartbeats 4000000
-- Clear denominators. m=tB, n=t²C, w=mean A, i=integral B.
def ray (a m n : Int) := a+2*m+n
theorem reconstruct (a m w : Int) (h : w=a+m) : m=w-a := by omega
theorem origin (s b : Int) (h : s+2*b=0) : s= -2*b := by omega
theorem eliminate (a a0 w m n : Int) (h : ray a m n=a0) (k : w=a+m) :
    n=a0+a-2*w := by unfold ray at h;omega
theorem total (a a0 w i : Int) (h : w=a0-i) (tail : w=a) :
    i=a0-a := by omega
theorem near (a a0 m n u j : Int) (h : ray a m n=a0)
    (b : m=u-j-n) : a0-a=2*u-2*j-n := by unfold ray at h;omega
theorem oneSided (a a0 m n u j : Int) (h : ray a m n=a0)
    (b : m=u-j-n) (pn : n≥0) (pj : j≥0) : a0-a≤2*u := by
  have := near a a0 m n u j h b;omega
theorem signAtOrigin (a a0 m n u j v : Int) (h : ray a m n=a0)
    (b : m=u-j-n) (pn : n≥0) (pj : j≥0) (readout : a0-a>2*v) :
    u>v := by have := oneSided a a0 m n u j h b pn pj;omega
theorem positiveAtOffset (a a0 m n v : Int) (h : ray a m n=a0)
    (pn : n≥0) (readout : a0-a<2*v) : m<v := by unfold ray at h;omega
theorem bounded (a a0 m n u j bound : Int) (h : ray a m n=a0)
    (b : m=u-j-n) (hn : n≤bound) (hj : j≤bound) :
    2*u≤a0-a+3*bound := by have := near a a0 m n u j h b;omega
-- Mellin monomials. a=m^2(m+1)^2, b=−m^3(m+1), c=m²(m²−1).
theorem monomial (m : Int) :
    (m+1)*(m+1)-2*(m*(m+1))+(m*m-1)=0 := by
  simp only [Int.add_mul,Int.mul_add,Int.one_mul,Int.mul_one];omega
theorem finiteSum (l : List (Int × Int × Int))
    (h : ∀ p ∈ l, ray p.1 p.2.1 p.2.2=0) :
    ray (l.map Prod.fst).sum (l.map fun p => p.2.1).sum (l.map fun p => p.2.2).sum=0 := by
  induction l with
  | nil => decide
  | cons p l ih =>
    have a := h p (by simp)
    have b := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons,List.sum_cons]
    unfold ray at *
    omega
theorem twoRivals : ray 14 0 0=14 ∧ (14:Int)-16<0 ∧ (14:Int)-12>0 := by decide
-- Interval cells already multiplied by a common positive measure.
structure Cell where
  lo : Int
  v : Int
  hi : Int
  left : lo≤v
  right : v≤hi
def sum (l : List Cell) (f : Cell → Int) := (l.map f).sum
theorem bracket (l : List Cell) :
    sum l Cell.lo ≤ sum l Cell.v ∧ sum l Cell.v ≤ sum l Cell.hi := by
  induction l with
  | nil => simp [sum]
  | cons x xs ih =>
    simp [sum] at *
    have := x.left
    have := x.right
    omega
theorem safe (l : List Cell) (p q r : Int) (h : p≤q) (j : q≤r) :
    (p>sum l Cell.hi → q>sum l Cell.v) ∧
    (r<sum l Cell.lo → q<sum l Cell.v) := by
  have := bracket l;omega
theorem unordered (l r : List Cell) (h : l.Perm r) (f : Cell → Int) : sum l f=sum r f := by
  induction h with
  | nil => rfl
  | cons a _ ih => simp [sum] at *; rw [ih]
  | swap a b l => simp [sum];omega
  | trans _ _ h k => exact Eq.trans h k
theorem commonBias (x y s : Int) : (x+s)-(y+s)=x-y := by omega
theorem independentNoise (x y x0 y0 e : Int)
    (h1 : x0-e≤x) (h2 : x≤x0+e) (j1 : y0-e≤y) (j2 : y≤y0+e) :
    x0-y0-2*e≤x-y ∧ x-y≤x0-y0+2*e := by omega
theorem unresolved (lo hi : Int) (h : lo≤0) (j : hi≥0) :
    ¬ (lo>0 ∨ hi<0) := by omega
theorem originFixture : ((14:Rat)-3782/289)*16=4224/289 ∧ (4224:Rat)/289>14 := by decide

#print axioms reconstruct
#print axioms origin
#print axioms eliminate
#print axioms total
#print axioms near
#print axioms oneSided
#print axioms signAtOrigin
#print axioms positiveAtOffset
#print axioms bounded
#print axioms monomial
#print axioms finiteSum
#print axioms twoRivals
#print axioms bracket
#print axioms safe
#print axioms unordered
#print axioms commonBias
#print axioms independentNoise
#print axioms unresolved
#print axioms originFixture
end Transfer
