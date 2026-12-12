import Std
namespace Return
-- Exact finite integer checks after clearing denominators.
def sg (b : Bool) : Int := if b then 1 else -1
def w (a b : Bool) := 2+(sg a + sg b)^2
def z (a b : Bool) := sg a*sg b
def sum (f : Bool → Bool → Int) :=
  f false false + f false true + f true false + f true true
theorem normalization : sum w=16 := by decide
theorem writer : ∀ a b, w a b = if a=b then 6 else 2 := by decide
theorem signed : sum (fun a b => z a b*z a b)=4 := by decide
theorem ignored : sum z = 0 := by decide
theorem charge (x y k l : Int) (h : x+y+k+l=9) : 8*x+8*y+8*(k+l)+1=73 := by omega
theorem momentum (x y k l : Int) (h : x+y+k+l=9) : x-6+(y-3)+k+l=0 := by omega
theorem momentum_rev (x y k l : Int) (h : x+y+k+l=9) : 6-x+(3-y)-k-l=0 := by omega
theorem loan (p q : Nat) (h : p+q=1) : (p=0 ∧ q=1) ∨ (p=1 ∧ q=0) := by omega
theorem swap_back (t : Bool × Bool) : Prod.swap (Prod.swap t)=t := rfl
theorem parity_kept (n : Nat) : n%2=(n+2)%2 := by omega
theorem common_phase (x y g : Int) : x+g-(y+g)=x-y := by omega
theorem cancel_spent (a u v : Int) (h : u=a+v) :
    u-(-a+v)=2*a := by omega
theorem unresolved (x y v : Int) : x+v-y-(x-v-y)=2*v := by omega
theorem minimax (m d t : Int) : m+d-t≥d ∨ t-(m-d)≥d := by omega
-- Scaled dark amplitude and target reconstruction, valid componentwise.
theorem echo (a b c l : Int) (h : a-l*b+c=0) : a=l*b-c := by omega
theorem defect (a b c l : Int) : a-(l*b-c)=a-l*b+c := by omega
theorem triangle (a b c r s t : Int)
    (h : -r≤a ∧ a≤r) (i : -s≤b ∧ b≤s) (j : -t≤c ∧ c≤t) :
    -(r+s+t)≤a+b-c ∧ a+b-c≤r+s+t := by omega
-- Two nontrivial rotations in the rational plane, scaled by 5 and 25.
def first (a b : Int) := (3*a-4*b,4*a+3*b)
theorem first_recurrence (a b : Int) :
    let v := first a b
    let u := first v.1 v.2
    (25*a-6*v.1+u.1,25*b-6*v.2+u.2)=(0,0) := by
  simp only [first, Prod.mk.injEq]
  omega
def second (a b : Int) := (7*a-24*b,24*a+7*b)
theorem second_recurrence (a b : Int) :
    let v := second a b
    let u := second v.1 v.2
    (625*a-14*v.1+u.1,625*b-14*v.2+u.2)=(0,0) := by
  simp only [second, Prod.mk.injEq]
  omega
-- A=(3,4)/5. Applying +(3,4)/5 or its inverse gives (-7,24)/25 or (25,0)/25.
def overlap (x y : Int) := 3*x+4*y
theorem equal_single : overlap (-7) 24=overlap 25 0 := by decide
theorem different_target : (-7:Int)≠25 := by decide
theorem repeat_discriminates : (-7:Int)*(-7)+24*24≠(-7)*25 := by decide
theorem replacement_blind : 3*overlap (-7) 24=3*overlap 25 0 := by decide
theorem clock_chord : (25:Int)-(-7)=32 := by decide
theorem quarter_turn (x y : Int) : -y * -y + x*x = x*x + y*y := by
  rw [Int.neg_mul_neg, Int.add_comm]
theorem mirror_sign (x y : Int) : x*(-y) = -(x*y) := by rw [Int.mul_neg]
end Return
