import Mathlib

namespace L476
noncomputable section

def pair (a b r w : ℝ) := a - r*b + (1-r)*w

theorem magnetic (a b r w field : ℝ) :
    pair (a+r*field) (b+field) r w = pair a b r w := by
  unfold pair
  ring

theorem xenon (x h y r s w : ℝ) :
    pair x h r w - pair x y s w = s*y-r*h+(s-r)*w := by
  unfold pair
  ring

theorem joint (x h y n r s t w : ℝ) :
    (1-t)*(pair x h r w - pair x y s w) - (s-r)*pair n y t w =
    (s-r*t)*y - r*(1-t)*h - (s-r)*n := by
  unfold pair
  ring

theorem drift (x h y n r s t w a b c : ℝ) :
    (1-t)*(pair x h r (w+a) - pair x y s (w+b)) - (s-r)*pair n y t (w+c) =
    (s-r*t)*y - r*(1-t)*h - (s-r)*n + (1-t)*((1-r)*a-(1-s)*b-(s-r)*c) := by
  unfold pair
  ring

theorem scale (r s t h y n k : ℝ) :
    (s-r*t)*(k*y)-r*(1-t)*(k*h)-(s-r)*(k*n) =
    k*((s-r*t)*y-r*(1-t)*h-(s-r)*n) := by ring

theorem causal (early late : ℝ) (bound : late ≤ (1-early)/2) :
    (early/2 + late)/(3/4) ≤ 2/3 := by linarith

theorem scoreGap (p : ℝ) (h : p ≤ 2/3) : 11/15-p ≥ 1/15 := by linarith

theorem globalFloor (p0 p1 p2 p3 : ℝ)
    (s : p0+p1+p2+p3=1) (e : p1+2*p2+3*p3=3/4)
    (a : 0 ≤ p2) (b : 0 ≤ p3) : p0 ≥ 1/4 := by linarith

theorem inversion (p f n : ℝ) (hn : 0 < n) (h : p = 2/3+f/(3*n)) :
    f = 3*n*(p-2/3) := by
  rw [h]
  field_simp
  <;> ring

end
end L476

#print axioms L476.magnetic
#print axioms L476.xenon
#print axioms L476.joint
#print axioms L476.drift
#print axioms L476.scale
#print axioms L476.causal
#print axioms L476.scoreGap
#print axioms L476.globalFloor
#print axioms L476.inversion
