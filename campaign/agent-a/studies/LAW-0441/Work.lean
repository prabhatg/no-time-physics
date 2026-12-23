import Mathlib
namespace L441

theorem screen (x y s a : ℝ) :
    x^2+y^2+2*s^2-a*(x+y)^2 =
    ((x-y)^2+4*s^2)/2+(1/2-a)*(x+y)^2 := by ring
theorem nullCancel (u v w : ℝ) :
    u^2 - 2*(u^2+v^2+w^2) + u^2 + 2*(v^2+w^2) = 0 := by ring
theorem noTrace (a : ℝ) (h : 2-4*a=0) : a=1/2 := by linarith
theorem shear (x y z : ℝ) (h : x+y=0) :
    x^2+y^2+2*z^2=2*(x^2+z^2) := by
  have : y = -x := by linarith
  rw [this]
  ring
theorem allScreens (x y z : ℝ) (h : x+y+z=0) (a : x+y=0) (b : x+z=0) :
    x=0 ∧ y=0 ∧ z=0 := by
  exact ⟨by linarith, by linarith, by linarith⟩
theorem moments (a b : ℝ) (n : 3*a+6*b=1) (i : a+b=3*(b/2)) :
    a=1/15 ∧ b=2/15 := by constructor <;> linarith
theorem fixedTotal (x y z : ℝ) :
    (2*(x^2+y^2+2*z^2)+(x+y)^2)/15-((x+y)/3)^2 =
    2/15*(x^2+y^2+2*z^2-(x+y)^2/3) := by ring
theorem spinPower (s : ℝ) :
    s - 2*s/3 + (2*s/15)/2 = (2/5)*s := by ring
theorem quadrupole (s : ℝ) : 4/32*4*(2/5)*s = s/5 := by ring
theorem ratio (w : ℝ) : (1-w)+w/6=1-5*w/6 := by ring
theorem gamma (w : ℝ) : (7+5*(1-2*w))/12=1-5*w/6 := by ring
theorem passive (p e q h l : ℝ) (hl : l ≠ 0) (hq : h*q=p) :
    p/l*(e-l*q) = p/l*e-h*q^2 := by
  rw [← hq]
  field_simp
  ring
theorem midpoint (a b c : ℝ) :
    -2*b*(a+2*b+c) - (a^2-2*b^2+c^2) = -((a+b)^2+(b+c)^2) := by ring
theorem complete (x d l t : ℝ) :
    -(d-l*t*x)^2 - 2*l*t*(d-l*t*x)*x = -d^2+l^2*t^2*x^2 := by ring
theorem splitStep (s : ℝ) (h : s<2) : (2:ℝ)/4*(1+s)<4 := by linarith
theorem phaseLoss (x y : ℝ) (h : x=-y) : x^2=y^2 := by rw [h]; ring
theorem intercept (a b x y z : ℝ) :
    (x+a+50*b)-2*(y+a+100*b)+(z+a+150*b)=x-2*y+z := by ring
theorem cut (m u : ℝ) (hu : |u| ≤ 1/25) (hm : m ≥ 1/5) :
    m+u ≥ 4/25 := by
  have h := (abs_le.mp hu).1
  linarith
end L441
#print axioms L441.screen
#print axioms L441.nullCancel
#print axioms L441.noTrace
#print axioms L441.shear
#print axioms L441.allScreens
#print axioms L441.moments
#print axioms L441.fixedTotal
#print axioms L441.spinPower
#print axioms L441.quadrupole
#print axioms L441.ratio
#print axioms L441.gamma
#print axioms L441.passive
#print axioms L441.midpoint
#print axioms L441.complete
#print axioms L441.splitStep
#print axioms L441.phaseLoss
#print axioms L441.intercept
#print axioms L441.cut
