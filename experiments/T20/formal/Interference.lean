import Lean

namespace T20
abbrev R := Std.Internal.Rat
structure Material where
  s : R
  a : R
  b : R

def initial : Material := ⟨1,0,0⟩
def contactA (v : Material) : Material :=
  ⟨(4*v.s-3*v.a)/5,(3*v.s+4*v.a)/5,v.b⟩
def contactB (v : Material) : Material :=
  ⟨(12*v.s-5*v.b)/13,v.a,(5*v.s+12*v.b)/13⟩
def u := contactB (contactB (contactA initial))
def v := contactA (contactA initial)
def aba := contactA (contactB (contactA initial))

-- r is port sign times Re(z^k); the marker trace sets the cross term to zero.
def intensity (r a b : R) := (a*a+b*b+2*r*a*b)/4
def prob (r : R) (u v : Material) :=
  intensity r u.s v.s + intensity r u.a v.a + intensity r u.b v.b
def rawB (r : R) (u v : Material) :=
  (u.s*u.b+v.s*v.b+r*(u.s*v.b+v.s*u.b))/2

theorem two_plates_real : ((3:R)/5)*((3:R)/5)-((4:R)/5)*((4:R)/5) = -((7:R)/25) := by decide
theorem clear_port : prob 1 u v = (293:R)/338 ∧ rawB 1 u v / prob 1 u v = (342048:R)/1237925 := by decide
theorem shifted_port : prob (-((7:R)/25)) u v = (3357:R)/8450 ∧
    rawB (-((7:R)/25)) u v / prob (-((7:R)/25)) u v = (546336:R)/1575925 := by decide
theorem unread_port : prob 0 u v = (1:R)/2 ∧ rawB 0 u v / prob 0 u v = (45696:R)/142805 := by decide
theorem dark_identical : prob (-1) aba aba = 0 ∧ rawB (-1) aba aba = 0 := by decide

#print axioms two_plates_real
#print axioms clear_port
#print axioms shifted_port
#print axioms unread_port
#print axioms dark_identical
end T20
