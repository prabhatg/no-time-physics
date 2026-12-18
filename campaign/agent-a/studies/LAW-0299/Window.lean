import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace Window
theorem recursive (t : ℝ) (n : ℕ) : t*t^n-t^(n+1)=0 := by ring
theorem terminal (t a b c : ℝ) : t*a+t*(t*b-a)+t^2*(t*c-b)=t^3*c := by ring
theorem variance (s E x : ℝ) : (x-s*E)^2=x^2-2*s*E*x+s^2*E^2 := by ring
theorem tail (u E w c : ℝ) (h : 0<u*E) (k : (u*E)^2*w ≤ c^2) :
    w ≤ (c/(u*E))^2 := by
  rw [div_pow]
  exact (le_div_iff₀ (pow_pos h 2)).mpr (by rwa [mul_comm])
theorem incidence (r j : ℤ) (h : r≤32) (l : 0≤j) : (r-j)*(j+1)≤272 := by
  nlinarith [show (j-15)*(j-16)≥0 by
    rcases le_or_gt j 15 with a|a
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)]
theorem strength (r u w d : ℝ) (a : 1-2*r ≤ w) (b : d ≤ u*r) :
    1-(2+u)*r ≤ w-d := by linarith
theorem compare (x y : ℝ) (p : 0<x) (h : x<y) : 1/y<1/x := by
  exact one_div_lt_one_div_of_lt p h
theorem neutralShift (j : ℤ) : 2*j+2*(j%2)≥2*j ∧
    2*j+2*(1-j%2)-2≤2*j := by omega
theorem trial (h a b : ℝ) (hp : 0<h) :
    -a-2*b*(b/h)+h*(b/h)^2= -a-b^2/h := by
  field_simp
  ring
theorem schur (m k v : ℝ) : m*(m*k^2-2*k*v)+v^2=(m*k-v)^2 := by ring
theorem lower (m k v : ℝ) (h : 0<m) : -v^2/m ≤ m*k^2-2*k*v := by
  apply (div_le_iff₀ h).mpr
  nlinarith [schur m k v,sq_nonneg (m*k-v)]
theorem young (x y : ℝ) : 2*x*y≤20*x^2+y^2/20 := by nlinarith [sq_nonneg (20*x-y)]
theorem split (x y lo hi : ℝ) (h : lo≤x) (k : y≤hi) :
    lo-hi≤x-y := by linarith
theorem mixed (x y : ℝ) (l : -164/10000000≤x) (h : y≤ -245/10000000) :
    8/1000000 < x-y := by linarith
theorem shift (r : ℝ) :
    512-(1336-72*r-6*(r*(r-1)/2)+24*(7/16)*(r*(r-1)/2))+(r-16)^2/4 =
    -760+64*r+r^2/4-9/2*(r*(r-1)/2) := by ring
theorem fold (x : ℝ) : (1/2:ℝ)*((x-16)^2/2)=(x-16)^2/4 := by ring
theorem fourth (m : ℝ) : m+6*(m*(m-1)/2)=3*m^2-2*m := by ring
theorem triplet (r : ℝ) : 3/4*(r*(r-1)/2)-3*r/8=3*r*(r-2)/8 := by ring
noncomputable def coeff (k : ℝ) := k*(13-k)/4
theorem creation (k : ℝ) : coeff (k+1)-coeff k=3-k/2 := by unfold coeff; ring
theorem ladder (k : ℝ) :
    10*(1-(k-1)/4)+coeff (k-1)=(9-k)*(4+k)/4 := by unfold coeff; ring
theorem equalEdges (k : ℝ) :
    coeff k*(9-k)*(4+k)=coeff (9-k)*k*(13-k) := by unfold coeff; ring
theorem fourthGap (x y e : ℝ) (a : 159/10000000000 < y-x)
    (b : e≤71/1000000000000) : 15/1000000000< (y-e)-(x+e) := by linarith
theorem comm (a b d : ℝ) (h : 0≤d) :
    a-b-d ≤ a-b := by linarith
theorem chirality : (3:ℤ)^2+4^2=5^2+0^2 := by decide
theorem nulls : (3:ℤ)-2*4+5=0 ∧ 2*3+4-2*5=0 := by decide
theorem cubic : (6:ℤ)+3+3*(-3)^3+2*(-3)^3+1+5^3=0 := by decide
theorem grav : (6:ℤ)+3+3*(-3)+2*(-3)+1+5=0 := by decide
theorem xy : (6:ℤ)+3*(-4)+3*2*9-2*3*9+6=0 := by decide
theorem yx : (6:ℤ)+3*16-3*4*3-2*9*3+36=0 := by decide
theorem x4 (q : ℤ) (h : q%2=1) : 2*q%4=2 := by omega
theorem code : (1:ℕ)+14+1=16 ∧ (1:ℕ)+8+7=16 := by decide
theorem signs (t s : ℤ) (h : 1+t+s=0) : -t=1+s := by omega
theorem slopes (v a b : ℝ) : (a-v)*b^2-(b-v)*a^2=(b-a)*(a*b-v*(a+b)) := by ring
theorem increasing (v a b : ℝ) (h : 0<v) (l : 2*v<a) (r : a<b) :
    0<(a-v)*b^2-(b-v)*a^2 := by
  rw [slopes]
  apply mul_pos (by linarith)
  nlinarith [mul_pos (show 0<a-2*v by linarith) (show 0<b by linarith),
    mul_pos h (show 0<b-a by linarith)]
theorem scale (l p s : ℝ) (h : l≠0) : 8*p*l^2*s/(3*l^2)=8*p*s/3 := by
  field_simp
  ring
theorem units (a t : ℝ) : (2*a)*t=a*(2*t) := by ring
theorem link (j e : ℝ) (he : 0<e) (hj : 0<j) : 0<8*j^2/e :=
  div_pos (mul_pos (by norm_num) (pow_pos hj 2)) he
theorem ising (J h c : ℝ) (a : 0≤J) (b : 0≤h) (p : c≤1) :
    (J-h)^2≤J^2+h^2-2*J*h*c := by nlinarith [mul_nonneg (mul_nonneg a b) (sub_nonneg.mpr p)]
end Window
#print axioms Window.recursive
#print axioms Window.terminal
#print axioms Window.variance
#print axioms Window.tail
#print axioms Window.incidence
#print axioms Window.strength
#print axioms Window.compare
#print axioms Window.neutralShift
#print axioms Window.trial
#print axioms Window.schur
#print axioms Window.lower
#print axioms Window.young
#print axioms Window.split
#print axioms Window.mixed
#print axioms Window.shift
#print axioms Window.fold
#print axioms Window.fourth
#print axioms Window.triplet
#print axioms Window.creation
#print axioms Window.ladder
#print axioms Window.equalEdges
#print axioms Window.fourthGap
#print axioms Window.comm
#print axioms Window.chirality
#print axioms Window.nulls
#print axioms Window.cubic
#print axioms Window.grav
#print axioms Window.xy
#print axioms Window.yx
#print axioms Window.x4
#print axioms Window.code
#print axioms Window.signs
#print axioms Window.slopes
#print axioms Window.increasing
#print axioms Window.scale
#print axioms Window.units
#print axioms Window.link
#print axioms Window.ising
