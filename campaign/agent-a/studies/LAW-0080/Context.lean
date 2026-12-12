import Std
namespace Context
-- Linear tomography. Units of 1/(16n), exact for rational tables.
theorem fibers (a b c d e f g h i n : Int)
    (r0 : a+b+c=8*n) (r1 : d+e+f=4*n) (r2 : g+h+i=4*n)
    (c0 : a+d+g=8*n) (c1 : b+e+h=4*n) (_c2 : c+f+i=4*n)
    (d0 : a+e+i=6*n) (d1 : d+h+c=5*n) (_d2 : g+b+f=5*n) :
    a=f+3*n ∧ h=f ∧ b=i+n ∧ d=i+n ∧ c=e+n ∧ g=e+n ∧ f+i+e=3*n := by
  omega

theorem attainable (x y z n : Int) (s : x+y+z=3*n)
    (u : 0≤x) (v : 0≤y) (w : 0≤z) :
    0≤n ∧ 0≤x+3*n ∧ 0≤y+n ∧ 0≤z+n ∧
    (x+3*n)+(y+n)+(z+n)=8*n ∧ (y+n)+z+x=4*n ∧
    (z+n)+x+y=4*n ∧ (x+3*n)+z+y=6*n ∧
    (y+n)+x+(z+n)=5*n ∧ (z+n)+(y+n)+x=5*n := by omega

-- Numerators of twice the real part and 2/sqrt(3) times the imaginary part.
def moments (x y z n : Int) : Int × Int :=
  (2*(3*x+3*n)-(3*y+2*n)-(3*z+2*n),3*y-3*z)

theorem conjugate_vertices (n : Int) :
    moments 0 (3*n) 0 n = (-7*n,9*n) ∧
    moments 0 0 (3*n) n = (-7*n,-9*n) ∧
    moments (3*n) 0 0 n = (20*n,0) := by
  unfold moments
  simp only [Prod.mk.injEq]
  omega

theorem product_center (n : Int) : moments n n n n = (2*n,0) := by
  unfold moments
  simp only [Prod.mk.injEq]
  omega

theorem resolve (x y z u v w : Int) (s : x+y+z=u+v+w)
    (p : 2*x-y-z=2*u-v-w) (q : y-z=v-w) : x=u ∧ y=v ∧ z=w := by omega

theorem one_axis_blind (x y z n : Int) :
   (moments x y z n).1 = (moments x z y n).1 := by
  unfold moments
  dsimp
  omega

theorem phase_local (i j : Nat) : (2*(i+j)+(i+j))%3=0 := by omega
theorem order_local (i j : Nat) : (2*(i+j)-(i+j))%3=(i+j)%3 := by omega

theorem disjoint {α β : Type} (f : α → α) (g : β → β) (s : α × β) :
    Prod.map f id (Prod.map id g s) = Prod.map id g (Prod.map f id s) := rfl

theorem discard_remote {α β : Type} (g : β → β) (s : α × β) :
    (Prod.map id g s).1 = s.1 := rfl

theorem local_sum (a b c : Int) (h : a+b+c=8) :
    (a+b+c)*2=16 := by omega

theorem converter (x y p q n : Int)
    (re : n-2*x=n-2*p) (im : n-2*y=n-2*q) : x=p ∧ y=q := by omega

theorem separated (a b z e : Int) (_e₁ : -e ≤ z-a) (e₂ : z-a ≤ e)
    (h : 2*e < b-a) : z-a < b-z := by omega

theorem ledger (n r s f : Nat) (h : r+s+f=n) : n+n=2*(r+s+f) := by omega

theorem echo (n : Nat) : (n+n)/2=n := by omega
theorem fold (n : Nat) (h : 2≤n) : (n+n)/2-(n-2)=2 := by omega
end Context

namespace Context
-- Extra diagnostic. Same mean overlap, unequal output on a product bath.
theorem extra_left (i j : Nat) : (2*i+j)%3=((i+j)+i)%3 := by omega
theorem extra_right (i j : Nat) : j%3=((i+j)+2*i)%3 := by omega
theorem distinct_outputs : (1: Int)*1 ≠ 1*4 := by decide
-- 16-cell counts for the three sum classes of a product preparation.
theorem product_moment (n : Int) :
    (4*n+n+n)-(2*n+2*n+n)=n := by omega
end Context

namespace Context
-- Exact product-bath expectation in Z[ω], ω²=−1−ω. Units 1/16.
def re (x : Nat) : Int := if x%3=0 then 1 else if x%3=1 then 0 else -1
def im (x : Nat) : Int := if x%3=0 then 0 else if x%3=1 then 1 else -1
def avg (u : Nat → Int) (a b : Nat) : Int :=
  4*u 0+2*u a+2*u (2*a)+2*u b+2*u (2*b)+u (a+b)+u (a+2*b)+u (2*a+b)+u (2*a+2*b)
def avgPair (a b : Nat) := (avg re a b,avg im a b)
theorem same_overlap : avgPair 1 0 = (4,0) ∧ avgPair 2 0 = (4,0) := by decide
theorem different_B : avgPair 2 1 = (1,0) ∧ avgPair 0 1 = (4,0) := by decide
theorem same_unit : avgPair 1 0 = avgPair 0 1 ∧ avgPair 1 2 = avgPair 1 1 := by decide
end Context
