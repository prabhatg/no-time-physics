import Mathlib
namespace L507
theorem factor (m x : ℝ) :
    (1+m/2)^2+(1-m/2)^2+2*(1+m/2)*(1-m/2)*x =
    4*(1-(1-m^2/4)/2*(1-x)) := by ring
theorem signGap (m x : ℝ) (h : 0 ≤ x) (u : x ≤ 1) :
    2 ≤ 2*(1+x)+m^2/2*(1-x) := by
  nlinarith [mul_nonneg (sq_nonneg m) (sub_nonneg.mpr u)]
theorem interval (m : ℝ) (h : 0 ≤ m) (u : m < 2) :
    0 < (1-m^2/4)/2 ∧ (1-m^2/4)/2 ≤ 1/2 := by
  constructor <;> nlinarith [sq_nonneg m]
theorem noWrap (L n : ℕ) (h : 50 ≤ L) (u : n ≤ 24) : 2*n+1 < L := by omega
theorem generating (v : ℝ) :
    16*(1-2*((25-v)/24)*(3/4)+(3/4)^2)=v := by ring
theorem range (v : ℝ) (a : 1 ≤ v) (b : v ≤ 49) :
    -1 ≤ (25-v)/24 ∧ (25-v)/24 ≤ 1 := by constructor <;> linarith
theorem tail : 7*(3/4:ℝ)^25 < 0.005268 := by norm_num
theorem flatCert :
    (4872496820419612366910940501993039309999963751155:ℝ) /
    5846006549323611672814739330865132078623730171904 + 7*(3/4)^25 < 0.84 := by norm_num
theorem fluxCert :
    (5324321459797478780056092448365582284101291324707:ℝ) /
    5846006549323611672814739330865132078623730171904 - 7*(3/4)^25 > 0.90 := by norm_num
theorem phase (x r : ℝ) (u : r ≤ 7) (h : 1 ≤ x*r) (a : 0 < r) :
    1/7 ≤ x := by
  by_contra! bad
  nlinarith [mul_lt_mul_of_pos_right bad a]
theorem expPoly : 2 < 1+(7:ℝ)/10+(7/10:ℝ)^2/2+(7/10:ℝ)^3/6 := by norm_num
theorem logOrder (t x y f p : ℝ) (a : 0 < t) (b : x < 0.84) (c : 0.90 < y)
    (u : f ≤ -2*t*(1-x)) (v : -2*1.4*t*(1-y) ≤ p) :
    0.04*t < p-f := by
  nlinarith [mul_lt_mul_of_pos_left b a, mul_lt_mul_of_pos_left c a]
theorem traceCS (n x : ℝ) (h : 0 < n) (a : (3*n)^2 ≤ 13*n*x) :
    9*n ≤ 13*x := by
  by_contra! bad
  nlinarith [mul_lt_mul_of_pos_left bad h]
theorem entropy : (320:ℕ)^5 < 25000^3 := by norm_num
theorem count (l : ℕ) (h : 2 ≤ l) : 4*l- (l-1) = 3*l+1 := by omega
theorem stripe (c s : ℝ) (a : c^2+s^2=1) :
    (1-c)^2+s^2-1=1-2*c := by nlinarith
theorem critical (r c : ℝ) (h : 2*c=2-r) :
    (2-r-c)^2+1-c^2=1 := by rw [show 2-r-c=c by linarith]; ring
theorem polarZero (a b x y : ℝ) (h : x=0) (k : y=0) :
    a*x+b*y=0 := by rw [h,k]; ring
theorem magnitude (A B : ℝ) (h : A ≤ 0.102) (k : B ≤ -0.250) :
    A+B ≤ -0.148 := by linarith
theorem transverse (A B : ℝ) (h : -0.014 ≤ A) (k : 0.053 ≤ B) :
    0.039 ≤ A+B := by linarith
theorem reciprocal (c x y : ℝ) : (c*x)*y=(c*y)*x := by ring
theorem crossover (u d p : ℝ) :
    ((u+d)+(u+p+d)-u-(u+p))/2=d := by ring
theorem history (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring
end L507

#print axioms L507.factor
#print axioms L507.signGap
#print axioms L507.interval
#print axioms L507.noWrap
#print axioms L507.generating
#print axioms L507.range
#print axioms L507.tail
#print axioms L507.flatCert
#print axioms L507.fluxCert
#print axioms L507.phase
#print axioms L507.expPoly
#print axioms L507.logOrder
#print axioms L507.traceCS
#print axioms L507.entropy
#print axioms L507.count
#print axioms L507.stripe
#print axioms L507.critical
#print axioms L507.polarZero
#print axioms L507.magnitude
#print axioms L507.transverse
#print axioms L507.reciprocal
#print axioms L507.crossover
#print axioms L507.history
