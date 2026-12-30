import Mathlib
namespace L497
variable (a b c d x y z u v w p q t f g j k : ℝ)
theorem pole : (x-d)*(x+d)+g^2 = x^2+g^2-d^2 := by ring
theorem modulus : (x^2-y^2)^2+(2*x*y)^2=(x^2+y^2)^2 := by ring
theorem defect : (x^2+y^2)+(x^2-y^2)=2*x^2 := by ring
theorem product : ((x-d)^2+g^2)*((x+d)^2+g^2) =
    (x^2+g^2-d^2)^2+(2*g*d)^2 := by ring
theorem maxDelay (hg : 0 < g) (hd : 0 < d) : 2*g/(g^2+d^2) ≤ 1/d := by
  apply (div_le_div_iff₀ (by positivity) hd).mpr
  nlinarith [sq_nonneg (g-d)]
theorem uniqueDelay (hg : 0 < g) (hd : 0 < d)
    (he : 2*g/(g^2+d^2)=1/d) : g=d := by
  have h := (div_eq_div_iff (by positivity) (ne_of_gt hd)).mp he
  nlinarith [sq_nonneg (g-d)]
theorem matched (hd : d^2=g^2+v^2*p^2) :
    x^2+g^2-d^2=x^2-v^2*p^2 := by linear_combination -hd
theorem onShell (hd : d^2=g^2+v^2*p^2) (he : x=v*p) :
    x^2+g^2-d^2=0 := by rw [he]; linear_combination -hd
theorem gapShift (hd : d^2=g^2+v^2*p^2) : (d-g)*(d+g)=v^2*p^2 := by
  linear_combination hd
theorem generator : (v*p*x+g*y)^2+(g*x-v*p*y)^2=(g^2+v^2*p^2)*(x^2+y^2) := by ring
theorem lossMixture : 1-((1-a)+a*x)=a*(1-x) := by ring
theorem lossDefect (hu : x^2+y^2=1) :
    1-((1-a+a*x)^2+(a*y)^2)=2*a*(1-a)*(1-x) := by
  linear_combination -a^2*hu
theorem localBand (hs : c^2+b^2=1) :
    (j*c-d)*(j*c+d)+(j*b)^2 = j^2-d^2 := by
  linear_combination j^2*hs
theorem shiftedBand (hs : c^2+b^2=1) :
    ((2*j-a)*c)^2+(a*b)^2-d^2 = 4*j*(j-a)*c^2+a^2-d^2 := by
  linear_combination a^2*hs
theorem uniqueBand (hj : 0 < j) (hc : c ≠ 0)
    (he : 4*j*(j-a)*c^2+a^2-d^2=0) (hm : a^2=d^2) : j=a := by
  have h : 4*j*(j-a)*c^2=0 := by linarith
  have h1 := (mul_eq_zero.mp h).resolve_right (pow_ne_zero 2 hc)
  exact sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_left (by positivity))
theorem reset (hj : 0 < j) (hd : 0 < d) (he : j^2=d^2) : j=d := by nlinarith
theorem timing (hj : j ≠ 0) (hb : b ≠ 0) :
    1/(j*b)=2*(1/(2*j*b)) := by field_simp <;> ring
theorem phaseRatio (h : u*w=v*x) (hw : w ≠ 0) (hv : v ≠ 0) :
    u/v=x/w := (div_eq_div_iff hv hw).mpr (by linarith)
theorem contactDifference (hp : u=1/(j*b)) (ht : t=1/(2*j*b)) (hj : j ≠ 0)
    (hb : b ≠ 0) : u=2*t := by rw [hp,ht]; field_simp <;> ring
theorem sumProduct (h : u^2+v^2=1) :
    (u^2-v^2)^2+(2*u*v)^2=1 := by rw [modulus,h]; norm_num
theorem rightResponse (hs : c^2+b^2=1) : (c-1)*c-b^2+1-c=2*c*(c-1) := by
  linear_combination -hs
theorem coherentFold : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring
theorem mirror : (a+b)^2-(a-b)^2=4*a*b := by ring
theorem binomial (hs : a+b=1) : (a+b)^2=1 := by rw [hs]; norm_num
theorem binomialFlip (hs : a+b=1) :
    b^3+3*a*b^2=3*b^2-2*b^3 := by linear_combination 3*b^2*hs
theorem zeroRecord (hv : x^2+y^2=1) (hx : x= -1) : y=0 := by
  rw [hx] at hv
  nlinarith
theorem slope (h : x^2=a+b*p) (k : y^2=a+b*q) :
    y^2*p-x^2*q=a*(p-q) := by linear_combination p*k-q*h
theorem growth (ha : 0 ≤ a) (hp : p ≤ q) (h : x^2=a+b*p) (k : y^2=a+b*q) :
    y^2*p ≤ x^2*q := by
  nlinarith [show y^2*p-x^2*q=a*(p-q) by linear_combination p*k-q*h]
theorem commonEnergy : (x+t)-(y+t)=x-y := by ring
theorem splitDelay : 2*(x^2+y^2)-(x+y)^2=(x-y)^2 := by ring
theorem vertex : (v^2*p^2)^2 = v^4*p^4 := by ring
theorem counter : (1-x^2)^2+4*x^2=(1+x^2)^2 := by ring
theorem stieltjes : (a-b)*(a+b)=a^2-b^2 := by ring
theorem narrowCost (ht : t>0) (hd : 2*t*x ≤ u) : x ≤ u/(2*t) := by
  apply (le_div_iff₀ (by positivity)).mpr
  linarith
def side (b : Bool) : ℤ := if b then -1 else 1
def signPath (i : Bool) : List Bool → ℤ
  | [] => 1
  | b :: tail => side i * side b * signPath b tail
def finalSide (i : Bool) : List Bool → Bool
  | [] => i
  | b :: tail => finalSide b tail
theorem telescopes (i : Bool) (xs : List Bool) :
    signPath i xs = side i * side (finalSide i xs) := by
  induction xs generalizing i with
  | nil => cases i <;> simp [signPath,finalSide,side]
  | cons b rest ih =>
    rw [signPath,finalSide,ih]
    have hh : side b * side b = 1 := by cases b <;> simp [side]
    calc
      _ = side i * (side b * side b) * side (finalSide b rest) := by ring
      _ = _ := by rw [hh,mul_one]
theorem transmitted (xs : List Bool) (hh : finalSide false xs = true) :
    signPath false xs = -1 := by rw [telescopes,hh]; simp [side]
theorem reflected (xs : List Bool) (hh : finalSide false xs = false) :
    signPath false xs = 1 := by rw [telescopes,hh]; simp [side]
theorem integratedCurrent (hj : j ≠ 0) : 2*j*(1/(2*j))=1 := by field_simp
theorem integratedEnd (hj : j ≠ 0) (hk : k ≠ 0) :
    j*(1/k+k/(4*j^2)-1/k)=k/2*(1/(2*j)) := by field_simp <;> ring
theorem arrivalSum (hj : j ≠ 0) (hk : k ≠ 0) :
    (a-1)*(1/k+k/(4*j^2))+1/k=a/k+(a-1)*k/(4*j^2) := by field_simp <;> ring
theorem arrivalBound (hj : j ≠ 0) (hk : 0 < k) :
    x*y/j ≤ x^2/k+y^2*k/(4*j^2) := by
  have e : x^2/k+y^2*k/(4*j^2)-x*y/j=(2*j*x-k*y)^2/(4*j^2*k) := by
    field_simp <;> ring
  apply sub_nonneg.mp
  rw [e]
  positivity
theorem matchedSlope (hj : j ≠ 0) :
    1/(2*j)+2*j/(4*j^2)=1/j := by field_simp <;> ring
theorem detunedSlope (hj : j ≠ 0) (hk : 0 < k) :
    1/k+k/(4*j^2)-1/j=(k-2*j)^2/(4*j^2*k) := by field_simp <;> ring
theorem chainMass (hj : j ≠ 0) (ha : a ≠ 0) (hz : z ≠ 0) :
    2*(z/(2*j*a^2))*a^2/z=1/j := by field_simp <;> ring
theorem echoFourth : (16*p^4)-4*p^4=12*p^4 := by ring
theorem gramA (hk : 0 < k) :
    ((1/k+k/4)^2-1/2)*(2*k/(k^2+2))+(1/k^2-1/4)*(k^3/(2*(k^2+2))) =
    2/(k^2+2)*(1/k+k/4) := by field_simp <;> ring
theorem gramB (hk : 0 < k) :
    (1/k^2-1/4)*(2*k/(k^2+2))+(1/k^2)*(k^3/(2*(k^2+2))) =
    2/(k^2+2)*(1/k) := by field_simp <;> ring
theorem slopeOne (hk : 0 < k) :
    (1/k+k/4)*(2*k/(k^2+2))+(1/k)*(k^3/(2*(k^2+2)))=1 := by field_simp <;> ring
theorem bestCost (h : 0 ≤ a-2*b*x+c*x^2) (hw : b=c*x) :
    c*x^2 ≤ a := by rw [hw] at h; linarith
theorem matchedCost : (2:ℝ)/(2^2+2)=1/3 := by norm_num
theorem endpointBound (u v : ℝ) (h : 0 ≤ a-2*u*v+v^2/3) (ht : u=v/3) :
    v^2/3 ≤ a := by rw [ht] at h; linarith
theorem impulseSum (h : q ≠ 0) :
    ((p+q)^2-p^2+(p-q)^2-p^2)/(2*q^2)=1 := by field_simp <;> ring
end L497

#print axioms L497.pole
#print axioms L497.modulus
#print axioms L497.defect
#print axioms L497.product
#print axioms L497.maxDelay
#print axioms L497.uniqueDelay
#print axioms L497.matched
#print axioms L497.onShell
#print axioms L497.gapShift
#print axioms L497.generator
#print axioms L497.lossMixture
#print axioms L497.lossDefect
#print axioms L497.localBand
#print axioms L497.shiftedBand
#print axioms L497.uniqueBand
#print axioms L497.reset
#print axioms L497.timing
#print axioms L497.phaseRatio
#print axioms L497.contactDifference
#print axioms L497.sumProduct
#print axioms L497.rightResponse
#print axioms L497.coherentFold
#print axioms L497.mirror
#print axioms L497.binomial
#print axioms L497.binomialFlip
#print axioms L497.zeroRecord
#print axioms L497.slope
#print axioms L497.growth
#print axioms L497.commonEnergy
#print axioms L497.splitDelay
#print axioms L497.vertex
#print axioms L497.counter
#print axioms L497.stieltjes
#print axioms L497.narrowCost
#print axioms L497.telescopes
#print axioms L497.transmitted
#print axioms L497.reflected
#print axioms L497.integratedCurrent
#print axioms L497.integratedEnd
#print axioms L497.arrivalSum
#print axioms L497.arrivalBound
#print axioms L497.matchedSlope
#print axioms L497.detunedSlope
#print axioms L497.chainMass
#print axioms L497.echoFourth
#print axioms L497.gramA
#print axioms L497.gramB
#print axioms L497.slopeOne
#print axioms L497.bestCost
#print axioms L497.matchedCost
#print axioms L497.endpointBound
#print axioms L497.impulseSum
