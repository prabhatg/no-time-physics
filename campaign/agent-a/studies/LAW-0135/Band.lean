import Std
open Std.Internal
namespace Band

-- Rational interval arithmetic for a two-harmonic potential.
set_option maxRecDepth 50000
set_option maxHeartbeats 8000000
def c1 (j : Rat) : Rat := 2*j*j/5
def c2 (j : Rat) : Rat := j*j/50
def A (j : Rat) := c1 j + c2 j
def B (j : Rat) := (c1 j * c1 j + c2 j * c2 j)/2
def cut (j n : Rat) := c2 j + c1 j*c1 j/(2*(4*n*n-4*j*j))+
  c2 j*c2 j/(2*(4*n*n-16*j*j))
def width (j n : Rat) := 2*A j*B j/((2*n-1)*(2*n-1-2*A j))
def lower (j n : Rat) := (25*n/2)*(cut j n-width j n)/(2*n+(cut j n+width j n)/(2*n))-1/32
def upper (j n : Rat) := (25*n/2)*(cut j n+width j n)/(2*n)+1/32
def guard (j n : Rat) := 4*j < n ∧ 2*A j < 2*n-1 ∧ 0 < cut j n-width j n ∧ cut j n+width j n < 1
def lowCase (n : Rat) := guard 1 n ∧ 9/100 < lower 1 n ∧ upper 1 n < 16/100
def highCase (n : Rat) := guard 2 n ∧ 46/100 < lower 2 n ∧ upper 2 n < 55/100

theorem low32 : lowCase 32 := by unfold lowCase guard; decide
theorem low64 : lowCase 64 := by unfold lowCase guard; decide
theorem high32 : highCase 32 := by unfold highCase guard; decide
theorem high64 : highCase 64 := by unfold highCase guard; decide

theorem budget (a b c : Int) (start : -1 ≤ a ∧ a ≤ 1)
    (stop : -1 ≤ b ∧ b ≤ 1) (drift : -2 ≤ c ∧ c ≤ 2) :
    -4 ≤ b-a+c ∧ b-a+c ≤ 4 := by omega
theorem register : (64*800+2:Nat) < 2^16 ∧ (800:Nat) < 2^10 := by decide
theorem boundary (x : Int) (h : 9 ≤ x ∧ x ≤ 16) : ¬ (46 ≤ x ∧ x ≤ 55) := by omega
theorem wraps (x : Int) : (x+128)%128=x%128 := by omega
theorem offset (a b c : Int) : (a+c)-(b+c)=a-b := by omega
theorem harmonic (a b e f u v : Int) (h : u=a+b+e) (k : v=4*a+b+f) :
    v-u=3*a+f-e ∧ 4*u-v=3*b+4*e-f := by omega
theorem twoBias (a b g h : Int) (p : g=a+b) (q : h=2*a+4*b) :
    4*g-h=2*a ∧ h-2*g=2*b := by omega
theorem ends (x y a : Int) : a + x-y = a-(y-x) := by omega

#print axioms low32
#print axioms low64
#print axioms high32
#print axioms high64
#print axioms budget
#print axioms register
#print axioms boundary
#print axioms wraps
#print axioms offset
#print axioms harmonic
#print axioms twoBias
#print axioms ends
end Band
