import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Pressure

-- Flat horizon heat flux in units of 3 M² H₀², D = -2 Hdot/H₀².
theorem invariant (d p r drift : ℝ)
    (flux : d = 3*(r+p)) (conservation : drift = 3*(r+p)) :
    d - drift = 0 := by linarith

theorem noAccel (d m r y : ℝ) (hm : 0 ≤ m) (hr : 0 ≤ r)
    (closure : y=m+r) (heat : d=3*m+4*r) : y - d/2 ≤ 0 := by linarith

theorem noExtra (y d f m r : ℝ)
    (closure : y=m+r) (heat : d=3*m+4*r)
    (claim : y-d/2=-(m+2*r)/2+f) : f=0 := by linarith

theorem exchanged (y d a b m r : ℝ)
    (closure : y=m+r+a*y-b*d/2) (heat : d=3*m+4*r) :
    (1-3*b/2)*d=3*(1-a)*y+r := by linarith

theorem metricFluid (y d m r x p : ℝ)
    (closure : x=y-m-r) (conservation : p=(d-3*m-4*r)/3-x) :
    y-d/2=-(m+2*r+x+3*p)/2 := by linarith

#print axioms invariant
#print axioms noAccel
#print axioms noExtra
#print axioms exchanged
#print axioms metricFluid
end Pressure
