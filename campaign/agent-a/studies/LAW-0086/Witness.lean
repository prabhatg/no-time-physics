import Std
namespace Witness
-- Phases on the integer cover, in arbitrary common subunits. Sum over a word
-- can include any ordered additive lag. G and launcher enter only as a sum.
def phase (g loader : Int) (word : List Int) := g + loader + word.sum
theorem twin (g l k : Int) (w : List Int) :
    phase (g+k) (l-k) w = phase g l w := by unfold phase; omega
theorem all_words (g l k : Int) (ws : List (List Int)) :
    ws.map (phase (g+k) (l-k)) = ws.map (phase g l) := by
  have h : phase (g+k) (l-k) = phase g l := funext (twin g l k)
  rw [h]
theorem mod_twin (g l k turn : Int) (w : List Int) :
    phase (g+k) (l-k) w % turn = phase g l w % turn := by rw [twin]
theorem free_shift (g k upstream : Int) :
    (g+k+upstream)-(g+upstream)=k := by omega
theorem composition (g l a b : Int) :
    phase g l [a] + phase g l [b] - phase g l [a,b] = g+l := by
  simp [phase]; omega
theorem order_error (g l a b z : Int) :
    phase g l [a] + phase g l [b] - (phase g l [a,b]+z) = g+l-z := by
  simp [phase]; omega
theorem central_bias (g k Q : Int) : (g+k*(Q-4))-g=k*(Q-4) := by omega
theorem minimax (x y z t : Int) (h : x-y>2*t) : x-z>t ∨ z-y>t := by omega

-- A physical phase flip is invisible to an isolated density matrix.
theorem same_product (x y : Int) : (-x)*(-y)=x*y := Int.neg_mul_neg x y
theorem swap_blind (a b : Int) : a*(-b) - b*(-a) = 0 := by
  rw [Int.mul_neg, Int.mul_neg, Int.mul_comm b a]; omega
theorem overlap_changes (a b x y : Int) : a*(-x)+b*(-y)= -(a*x+b*y) := by
  rw [Int.mul_neg,Int.mul_neg]; omega
theorem flip_compensates (v : Int) : -(-v)=v := by omega

-- Transfer inequality on an integer grid. r is a scaled squared residual.
theorem weighted_residual (r a b c x y z k : Int)
    (h : r ≤ a+b+c) (h1 : a ≤ x) (h2 : b ≤ y) (h3 : c ≤ z)
    (cap : x+y+z ≤ k) : r ≤ k := by omega
theorem summed_bound (s t f u v : Int)
    (p : s ≤ t+f) (q : f ≤ u+v) : s ≤ t+u+v := by omega
theorem weights (x y z e : Int) (a : x+y+z=0)
    (h : -e≤x ∧ x≤e) (i : -e≤y ∧ y≤e) (j : -e≤z ∧ z≤e) :
    x.natAbs+y.natAbs+z.natAbs ≤ 2*e := by omega
theorem total_variation (x y z t : Int)
    (h : -t≤x ∧ x≤t) (k : -t≤y ∧ y≤t) (r : -t≤z ∧ z≤t) :
    -(3*t)≤x+y-z ∧ x+y-z≤3*t := by omega

def sign (x : Bool) : Int := if x then 1 else -1
def weight (x y : Bool) := 2+(sign x+sign y)^2
theorem writer : ∀ x y, weight x y=if x=y then 6 else 2 := by decide
theorem norm : weight true true + weight true false +
    weight false true + weight false false=16 := by decide
theorem cancels : ∀ y, sign true * sign y + sign false * sign y = 0 := by decide
theorem signed : ∀ x y, (sign x * sign y)^2=1 := by decide
theorem charge_interference (j k l : Int) :
    (3+j-k-l=5-k-l ↔ j=2) ∧ (3+j-k-l+2=5-k-l ↔ j=0) := by omega
theorem shell (k l : Int) (a : 0≤k ∧ k≤1) (b : 0≤l ∧ l≤1) :
    3≤5-k-l ∧ 5-k-l≤5 := by omega
theorem cross (i j : Int) (a : 0≤i ∧ i≤2) (b : 0≤j ∧ j≤2)
    (eq : 6-i=6-j-2) : i=2 ∧ j=0 := by omega
theorem near_edge (j k l h : Int) (a : 0≤j ∧ j≤2)
    (b : 0≤k ∧ k≤1) (c : 0≤l ∧ l≤1) (u : 0≤h ∧ h≤1) :
    3+j-k-l+2*h<2 ↔ j=0 ∧ k=1 ∧ l=1 ∧ h=0 := by omega
theorem detector (j k l h f : Int) :
    6-j-2*h+(3+j-k-l+2*h-2*f)+k+l+2*f=9 := by omega
theorem parity (n : Nat) : (n+2)%2=n%2 := by omega
theorem dc (x y z t c : Int) :
    ((x-c)-(z-c),(t-c)-(y-c))=(x-z,t-y) := by
  simp only [Prod.mk.injEq]; omega
theorem fixed_total (q n : Int) : 8*(q-n)+8*n=8*q := by omega
theorem impulse (a b c : Int) (h : a+b+c=9) : a-6+(b-3)+c=0 := by omega
theorem pump (n f : Nat) : n+f-f=n := by omega
end Witness
