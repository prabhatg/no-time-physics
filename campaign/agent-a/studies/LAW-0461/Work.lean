import Mathlib
namespace L461

theorem ward (a b c d : ℝ) (u : a+b=0) (v : b+c=0) (w : c+d=0) :
    b= -a ∧ c=a ∧ d= -a := by constructor <;> [linarith; constructor <;> linarith]

theorem balance (p v s h : ℝ) :
    p*v-(p*v+s)+s+p*h-p*h=0 := by ring
theorem reversal (a b c : ℝ) : (a-b)+(b-c)=a-c := by ring
theorem dof (d : ℝ) :
    (d+1)*(d+2)/2-2*(d+1)=(d+1)*(d-2)/2 := by ring
theorem dimension (n d : ℕ) (hn : 0 < n) (hd : 3 ≤ d)
    (hs : d < n*n) (h : n ≤ 2) : n=2 ∧ d=3 := by
  interval_cases n <;> norm_num at hs <;> omega
theorem rival : 4 < (3:ℕ)*3 := by decide
theorem energy (x y z b : ℝ) (h : z=(2-4*b)*y-x) :
    (z-y)^2+4*b*z*y=(y-x)^2+4*b*y*x := by rw [h]; ring
theorem energySplit (x y b : ℝ) :
    (y-x)^2+4*b*x*y=(1-b)*(y-x)^2+b*(y+x)^2 := by ring
theorem corner (j : ℝ) : -(j+1)+2*j-(j-1)=0 := by ring
theorem stableAlternative (x : ℝ) (hl : 0 < x) (hh : x ≤ 4) :
    0 < x*(1-x/8) ∧ x*(1-x/8) < 4 := by
  constructor
  · exact mul_pos hl (by linarith)
  · nlinarith [sq_nonneg (x-4)]
theorem lowCube (x q : ℝ) (h : 0 < x) (hu : x ≤ 15/4)
    (l : -5*x^2/4 ≤ q) (r : q ≤ 5*x^2/4) :
    0 < x+q/100 ∧ x+q/100 < 4 := by
  constructor <;> nlinarith
theorem highCube (w s p : ℝ) (hw : 0 < w) (hp : 0 < p)
    (hs : s^2 ≤ 6*(7/16:ℝ)^2*w) :
    p*(-w/2+s^2/6) < 0 := by
  exact mul_neg_of_pos_of_neg hp (by linarith)
theorem cubeIdentity (a b c d e f : ℝ) :
    a*f+b*e+c*d-((c+d-b-e)^2+(c+d-a-f)^2+(b+e-a-f)^2)/6 =
    -(a^2+b^2+c^2+d^2+e^2+f^2)/2+(a+b+c+d+e+f)^2/6 := by ring
theorem smear (v k w a b : ℝ) (h : w=v*k) :
    w*a*(b*v) = k*b*(a*v*v) := by rw [h]; ring
theorem tt (w k v : ℝ) (h : k*v=w) (a : w^2=2*k^2) (b : k ≠ 0) :
    v^2=2 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 b)
  calc
    k^2*v^2=(k*v)^2 := by ring
    _ = 2*k^2 := by rw [h,a]
    _ = k^2*2 := by ring
theorem transit (m p d : ℝ) (h : d=p) (k : m+d=0) : m= -p := by linarith
theorem cornerResonance (j : ℝ) : (j+2)-2*(j+1)+j=0 := by ring
theorem secant (b : ℝ) : 1-(1-4*b+4*b^2)=4*b*(1-b) := by ring
theorem angular (t : ℝ) : 5*t/2= -15*(-t/6) := by ring
theorem central (t : ℝ) : 5*t/2-15*t/6=0 := by ring
theorem tilt (a c : ℝ) : (3*3/2-9+15*c/2)*(a/12)=(5*c-3)*a/8 := by ring
theorem intercept (c u : ℝ) : (5*c-3)/8-5*((c-u)/8)=(5*u-3)/8 := by ring
theorem noPeriodicDerivation (a b c : ℝ) (h : b=a+a) (i : c=b+a)
    (j : 0=c+a) : a=0 := by linarith
theorem margin (d b s : ℝ) (hd : 1/10 ≤ d) (hb : b ≤ 1/100) (hs : s ≤ 1/100) :
    2*b+6*s < d := by linarith

end L461
#print axioms L461.ward
#print axioms L461.balance
#print axioms L461.reversal
#print axioms L461.dof
#print axioms L461.dimension
#print axioms L461.rival
#print axioms L461.energy
#print axioms L461.energySplit
#print axioms L461.corner
#print axioms L461.stableAlternative
#print axioms L461.lowCube
#print axioms L461.highCube
#print axioms L461.cubeIdentity
#print axioms L461.smear
#print axioms L461.tt
#print axioms L461.transit
#print axioms L461.cornerResonance
#print axioms L461.secant
#print axioms L461.angular
#print axioms L461.central
#print axioms L461.tilt
#print axioms L461.intercept
#print axioms L461.noPeriodicDerivation
#print axioms L461.margin
