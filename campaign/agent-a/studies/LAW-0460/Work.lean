import Mathlib
namespace L460

theorem shear (a b c d e f : ℝ) :
    a*b+b*c+c*a-d^2-e^2-f^2=(a+b+c)^2/3-
      (a^2+b^2+c^2+2*(d^2+e^2+f^2)-(a+b+c)^2/3)/2 := by ring

theorem legendre (z : ℝ) : z^2=(1+2*((3*z^2-1)/2))/3 := by ring
theorem dwave (a b : ℝ) : ((3*(2*a/3+2*b/5)-(2*a+2*b/3))/2)/64=b/240 := by ring
theorem waveRatio (a b c : ℝ) (h : a+b+c=0) : 3*a+b+c= -2*(b+c) := by linarith
theorem phaseFreedom (a b c : ℝ) (h : b ≠ c) : a+b ≠ a+c := by exact fun e => h (add_left_cancel e)

theorem critical (a m : ℝ) :
    a-2*m^2=a-2*(2*m)*m+(2*m)^2/2 := by ring
theorem kernel (s u m : ℝ) (hs : 0 < s) (h : s*u-2*s*m=0) : u=2*m := by
  apply (mul_left_cancel₀ hs.ne' : s*u=s*(2*m) → u=2*m)
  linarith
theorem unstable (g : ℝ) (hg : 2 < g) : 1/2-g/4 < 0 := by linarith
theorem displace (s t a b d : ℝ) : s*t*((a+d)-(b+d))^2=s*t*(a-b)^2 := by ring
theorem bareSplit (s x : ℝ) : s^2=(s-x)*(s+x)+x^2 := by ring
theorem dyson (g p r : ℝ) (h : r=p+g*p*r) : (1-g*p)*r=p := by linarith
theorem denominator (x l : ℝ) :
    1-2*(1/2-x+x^2*l)=2*x*(1-x*l) := by ring
theorem edge (r : ℝ) (h : 2*r=1/2) : r=1/4 := by linarith
theorem fraction : ((1/4:ℝ)/(1/3))=3/4 := by norm_num
theorem remainder : (1/3:ℝ)-1/4=1/12 := by norm_num
theorem noRoot (h p : ℝ) (ha : 0 < h) (hb : p ≤ 1/2) : 0 < 1+h-2*p := by linarith
theorem sameCone (a : ℝ) : 1-a/2+a/2=1 := by ring
theorem speeds (c b : ℝ) : 3*(c+2*b/3)-4*(c+b/2)+c=0 := by ring
theorem helicity (h : ℤ) (a : 0 ≤ h) (b : 2*h ≤ 2) : h=0 ∨ h=1 := by omega
theorem dust (x : ℝ) : (-x/3)^2+(-x/3)^2+(2*x/3)^2=2*x^2/3 := by ring
theorem extraScalar (c : ℝ) (h : 0 ≤ c) : -1/2 < -1/3+c := by linarith
theorem thresholdRival (b a : ℝ) (hb : 0 < b) (ha : 0 < a)
    (hc : a*b < 1) : b < b/(1-a*b) := by
  rw [lt_div_iff₀ (by linarith : 0 < 1-a*b)]
  nlinarith [mul_pos ha (sq_pos_of_pos hb)]
theorem margin (d b s : ℝ) (hd : 1/10 ≤ d) (hb : b ≤ 1/100) (hs : s ≤ 1/100) :
    2*b+6*s < d := by linarith

end L460
#print axioms L460.shear
#print axioms L460.legendre
#print axioms L460.dwave
#print axioms L460.waveRatio
#print axioms L460.phaseFreedom
#print axioms L460.critical
#print axioms L460.kernel
#print axioms L460.unstable
#print axioms L460.displace
#print axioms L460.bareSplit
#print axioms L460.dyson
#print axioms L460.denominator
#print axioms L460.edge
#print axioms L460.fraction
#print axioms L460.remainder
#print axioms L460.noRoot
#print axioms L460.sameCone
#print axioms L460.speeds
#print axioms L460.helicity
#print axioms L460.dust
#print axioms L460.extraScalar
#print axioms L460.thresholdRival
#print axioms L460.margin
