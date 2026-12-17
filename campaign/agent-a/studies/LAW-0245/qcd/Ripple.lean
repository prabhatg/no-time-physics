import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Ripple

theorem conservation (r f p : ℝ) (hp : 3*p = r*(1-f)) :
    (f-4)*r = -3*(r+p) := by linarith

theorem entropy (r f s T : ℝ) (h : 3*s*T = (4-f)*r) :
    T*(-3*s) = (f-4)*r := by linarith

theorem pressureSlope (r f g c : ℝ) (h : 3*c*(4-f) = 4-f+g) :
    3*c*(f-4)*r = ((f-4)-g)*r := by
  have h1 := congrArg (fun z : ℝ => z*r) h
  dsimp at h1
  linarith

theorem compact (x dx ddx : ℝ) (h : x = 0) :
    x^6 = 0 ∧ 6*x^5*dx = 0 ∧ 30*x^4*dx^2+6*x^5*ddx = 0 := by
  simp [h]

theorem varyingPhase (a b c f w u g v t : ℝ) :
    a*(f*(f*w+u)*b+((g*w+f*u)+v)*b-(f*w+u)*t*c
      -f*w*t*c-u*t*c+w*(f*t/2)*c-w*t^2*b) =
    a*(((f*f+g-t*t)*w+2*f*u+v)*b-(3/2*f*w+2*u)*t*c) := by ring

theorem relative (w z h r d c dh : ℝ) :
    let dv := -(1+c)*w-(3-d)*h*z-r
    2*w*z+2*z*dv+3*dh*w*z+3*h*(z*z+w*dv)+3*h*(w^2+z^2+3*h*w*z)
     = 3*dh*w*z-(2*z+3*h*w)*(c*w-d*h*z+r) := by
    dsimp
    ring

#print axioms conservation
#print axioms entropy
#print axioms pressureSlope
#print axioms compact
#print axioms varyingPhase
#print axioms relative
end Ripple
