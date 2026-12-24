import Mathlib
namespace L467

theorem charge (a d j : ℝ) : (d-2*j)-2*(a-j)=d-2*a := by ring

theorem pulse (c r : ℝ) : c*(1-r)-(c-r)=r*(1-c) := by ring

theorem infer (r R c u : ℝ) (h : R*(c-r)=u*(1-r)) :
    (R-u)*r=R*c-u := by linarith

theorem hot (r y : ℝ) :
    1+(3*r-2)*y=0 ↔ (2-3*r)*y=1 := by constructor <;> intro <;> linarith

theorem thermalSign (r y : ℝ) (p : 0 < y) (h : (2-3*r)*y=1) :
    3*r < 2 := by
  by_contra! k
  nlinarith [mul_nonneg (sub_nonneg.mpr k) p.le]

theorem cutoff (r z : ℝ) (p : 2/9 < r) (q : 0 < z) (h : (2-3*r)*z=12) :
    9 < z := by nlinarith [mul_pos (sub_pos.mpr p) q]

theorem benchmark (z : ℝ) (h : (2-3*(1/3:ℝ))*z=12) : z=12 := by linarith

theorem unequalBath (x s : ℝ) (h : 2*x ≤ s) : 1+s-2*x ≥ 1 := by linarith

theorem thermalX (y : ℝ) : 3/2-9*y+36*y^2=36*(y-1/8)^2+15/16 := by ring

theorem orderedSquare (r x z : ℝ) :
    4*r*((1-x)*z/2+r*z^2/4)=(r*z-(x-1))^2-(x-1)^2 := by ring

theorem ground (r x z : ℝ) (p : 0 < r) :
    -(x-1)^2 ≤ 4*r*((1-x)*z/2+r*z^2/4) := by
  rw [orderedSquare]
  linarith [sq_nonneg (r*z-(x-1))]

theorem vacuum (x : ℝ) :
    4*x+2*(x-1)^2*(x-9/2)=(x-3)^2*(2*x-1) := by ring

theorem vacuumStrict (x k : ℝ) (a : 1 < x) (b : k < 9/2) :
    0 < 4*x+2*(x-1)^2*(x-k) := by
  have e : 0 < (x-1)^2 := sq_pos_of_ne_zero (by linarith)
  have t : 0 ≤ (x-3)^2*(2*x-1) := mul_nonneg (sq_nonneg _) (by linarith)
  linarith [vacuum x, mul_pos e (sub_pos.mpr b)]

theorem lowerBranch (x k : ℝ) (a : 1 < x) (b : x < k) :
    2*x+(x-1)^2*(x-k)<2*x := by
  have e : 0 < (x-1)^2 := sq_pos_of_ne_zero (by linarith)
  linarith [mul_pos e (sub_pos.mpr b)]

theorem slope (x k : ℝ) :
    2*x^3-(2+k)*x^2+k=(x-1)*(2*x^2-k*x-k) := by ring

theorem minRoot (x : ℝ) (h : x^2=33) :
    2*((3+x)/4)^2-3*((3+x)/4)-3=0 := by nlinarith

theorem touch (m e f : ℝ) (p : 0 < m) (h : f ≤ e) : 0 < m+e-f := by linarith

theorem realOdd (m w : ℝ) (p : 0 < m) (q : m ≤ 2*w) :
    m < m+2*w := by linarith

theorem shell (W m p : ℝ) (h : 2*W*p=W^2-m^2) :
    (W-p)^2=p^2+m^2 := by nlinarith

theorem pairEdge (p d x t : ℝ) (h : 2*d*t=(p+x)^2-d^2) :
    d^2+2*d*t=(p+x)^2 := by linarith

theorem heatWeight (a : ℝ) :
    7*(1-a^9)-9*a^2*(1-a^7)=7-9*a^2+2*a^9 := by ring

theorem factor (a : ℝ) :
    7-9*a^2+2*a^9=(1-a)^2*(7+14*a+12*a^2+10*a^3+8*a^4+6*a^5+4*a^6+2*a^7) := by ring

theorem scale (k v : ℝ) : (2*k)^10*v=1024*(k^10*v) := by ring

theorem blind (n : ℝ) : n*0=0 := by ring
end L467
#print axioms L467.charge
#print axioms L467.pulse
#print axioms L467.infer
#print axioms L467.hot
#print axioms L467.thermalSign
#print axioms L467.cutoff
#print axioms L467.benchmark
#print axioms L467.unequalBath
#print axioms L467.thermalX
#print axioms L467.orderedSquare
#print axioms L467.ground
#print axioms L467.vacuum
#print axioms L467.vacuumStrict
#print axioms L467.lowerBranch
#print axioms L467.slope
#print axioms L467.minRoot
#print axioms L467.touch
#print axioms L467.realOdd
#print axioms L467.shell
#print axioms L467.pairEdge
#print axioms L467.heatWeight
#print axioms L467.factor
#print axioms L467.scale
#print axioms L467.blind
