import Mathlib
namespace L506
open Finset
theorem heavy (m : ℝ) : 3*(4+m)-4=8+3*m := by ring
theorem singlet (x y z : ℝ) (h : x+y+z=0) : (x+y)/3= -z/3 := by linarith
theorem reflection (m : ℝ) (h : 0 ≤ m) : 0 < 2/(3*(4+m)^4) := by positivity
theorem tetraFrame (x y z : ℝ) :
    (x+y+z)^2+(x-y-z)^2+(-x+y-z)^2+(-x-y+z)^2=4*(x^2+y^2+z^2) := by ring
theorem inverseFloor (u h m : ℝ) (hu : 0 ≤ u) (hm : 0 ≤ m)
    (hh : h ≤ (4/3)*u) : (8/3)*u ≤ (4+m)*u-h := by nlinarith
theorem bend : ((-1:ℝ)/3)^4=1/81 ∧ 3*((-1:ℝ)/3)^4=1/27 := by norm_num
theorem cauchyLoop (a b c d : ℝ) :
    (a+b+c+d)^2 ≤ 4*(a^2+b^2+c^2+d^2) := by
  nlinarith [sq_nonneg (a-b), sq_nonneg (a-c), sq_nonneg (a-d),
    sq_nonneg (b-c), sq_nonneg (b-d), sq_nonneg (c-d)]

theorem loopEnergy (x g e : ℝ) (a : x ≤ 4*g) (b : 0 ≤ g) (c : g ≤ 2*e) :
    x ≤ 8*e := by linarith
theorem coercivity (t f e : ℝ) (hf : 0 ≤ f) (a : t^2*f/4 ≤ 16*e) :
    t^2/64*f ≤ e := by linarith
theorem retain (t f e r : ℝ) (hf : 0 ≤ f) (a : t^2/64*f ≤ e)
    (b : r ≤ 8*(t^2/2000)*f) : e/2 ≤ e-r := by
  linarith [mul_nonneg (sq_nonneg t) hf]

theorem endpoint (x y v u : ℝ) (a : x^2*v^2 ≤ 16*u) (hu : 0 ≤ u)
    (b : y^2*u ≤ 16) : x^2*y^2*v^2 ≤ 256 := by
  linarith [mul_le_mul_of_nonneg_left a (sq_nonneg y)]

theorem parityCount (a b n : ℕ) (h : a+b=n) : n ≤ 2*a ∨ n ≤ 2*b := by omega
theorem cost (l b r : ℕ) (h : 8*b ≤ 3*l) (f : l ≤ r+2*b) : l ≤ 4*r := by omega
theorem pathP (p : ℝ) (h : 0 ≤ p) (a : p ≤ 17/30000) :
    16^8*p^3 ≤ (0.98:ℝ)^8 := by
  have x := pow_le_pow_left₀ h a 3
  linarith
theorem density (d : ℝ) (hd : 0 ≤ d) (hu : d ≤ 8) :
    (2*d+1)*(1/10000)/3 ≤ 17/30000 := by linarith
theorem lengthRate (t : ℝ) (h : 0 < t) (hu : t ≤ 1) :
    t^2/10000 ≤ (t^2/2000)/(1+t^2/2000)/4 := by
  rw [le_div_iff₀ (by norm_num : (0:ℝ)<4), le_div_iff₀ (by positivity : 0 < 1+t^2/2000)]
  have a : t^2 ≤ 1 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left a (sq_nonneg t)]
theorem scale : (1:ℝ)/10000^2/10000=1/1000000000000 := by norm_num
theorem clash : (0.000510999:ℝ)/12208900000000000000 < 1/1000000000000 := by norm_num
theorem trial (x y z : ℝ) : (z+1)*(z+x)*(z+y) =
    z^3+(1+x+y)*z^2+(x+y+x*y)*z+x*y := by ring
theorem cancel (x y : ℝ) :
    x*y-x*(x+y+x*y)+x^2*(1+x+y)-x^3=0 := by ring
theorem population (a b : ℝ) (h : a=0) :
    a*b=0 := by rw [h,zero_mul]
theorem parity (x y : ℝ) :
    (x+y)^2-(x-y)^2=4*x*y := by ring
theorem contrast (x y : ℝ) :
    (x+y)^2+(x-y)^2=2*(x^2+y^2) := by ring
end L506

#print axioms L506.heavy
#print axioms L506.singlet
#print axioms L506.reflection
#print axioms L506.tetraFrame
#print axioms L506.inverseFloor
#print axioms L506.bend
#print axioms L506.cauchyLoop
#print axioms L506.loopEnergy
#print axioms L506.coercivity
#print axioms L506.retain
#print axioms L506.endpoint
#print axioms L506.parityCount
#print axioms L506.cost
#print axioms L506.pathP
#print axioms L506.density
#print axioms L506.lengthRate
#print axioms L506.scale
#print axioms L506.clash
#print axioms L506.trial
#print axioms L506.cancel
#print axioms L506.population
#print axioms L506.parity
#print axioms L506.contrast
