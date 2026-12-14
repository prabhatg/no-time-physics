-- Denominator-cleared consequences of the projected mixed rows.
namespace Boundary
-- a = (h2-h1)y², b = (h11*x+h9*v)y, c = h12*y²,
-- d = h13*x*v, e = h14*x*v, f = u6*y³.
theorem transverse (a b c d e f : Int) (h : d=3*e) :
  93*a-96*b+72*c-80*d+336*e+717*f=0 ↔
  24*c= -31*a+32*b-32*e-239*f := by omega

theorem unique (a b c c' d e f : Int)
    (s : 93*a-96*b+72*c-80*d+336*e+717*f=0)
    (t : 93*a-96*b+72*c'-80*d+336*e+717*f=0) : c=c' := by omega

theorem cubic (b p : Int) (h : 3*b= -8*p) : 3*b+8*p=0 := by omega

-- Each variable represents its velocity times the nonzero chart pivot.
theorem velocities (u v w q r : Int)
    (h₁ : -2*u=0) (h₂ : 4*v=0) (h₃ : -10*w=0) (h₄ : 2*q=0) (h₅ : r=0) :
    u=0 ∧ v=0 ∧ w=0 ∧ q=0 ∧ r=0 := by omega
#print axioms transverse
#print axioms unique
#print axioms cubic
#print axioms velocities
end Boundary
