import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace Volume
theorem split (V : ℝ) (h : 0 < V) : V * (1/V)^16 = 1/V^15 := by
  field_simp
  ring
theorem dilution (V : ℝ) : 1/(2*V)^15 = (1/V^15)/32768 := by
  rw [mul_pow]; ring_nf
theorem tilt (d u s V : ℝ) (hu : 0 < u) (hv : 0 < V)
    (a : s < d/(4*u*V)) : d/2 < d - 2*s*u*V := by
  have b := (lt_div_iff₀ (by positivity : 0 < 4*u*V)).mp a
  linarith
theorem transfer (T w M v d : ℝ) (h : 0 < T)
    (k : w*T*(1-M*T) ≤ v+T*d) : w*(1-M*T)-v/T ≤ d := by
  field_simp
  rw [div_le_iff₀ h]
  linarith
theorem residual (m L x : ℝ) (h : 0 < m) (k : m^2*x ≤ L) :
    x ≤ L/m^2 := (le_div_iff₀ (by positivity)).mpr (by rwa [mul_comm])
theorem schur (a b m : ℝ) (h : 0<m) : -(b^2)/m ≤ m*a^2-2*a*b := by
  rw [div_le_iff₀ h]
  nlinarith [sq_nonneg (m*a-b)]
theorem level (z lo hi T : ℝ) (a : z ≤ hi) (b : hi < lo) (c : lo ≤ T) :
    z < T := lt_of_le_of_lt a (lt_of_lt_of_le b c)
theorem trial (x y d t : ℝ) (p : x+y=1) (a : d^2*x ≤ t) (b : d^2*y ≤ 1-t) :
    d^2 ≤ 1 := by nlinarith [congrArg (fun z => d^2*z) p]
theorem axial (s c : ℝ) (h : s^2+c^2=1) :
    s^2+(1-c)^2=2*(1-c) := by linarith
theorem corner (d t I : ℝ) (h : 0<I) (a : t^2*I=1) (b : d^2*I ≤ 1) :
    d^2 ≤ t^2 := by exact le_of_mul_le_mul_right (by linarith) h
theorem spectral (s t E A B : ℝ) (h : (E-s)^2*A=t^2*B)
    (e : A≥0) (r : ℝ) (k : r^2≤(E-s)^2) : r^2*A≤t^2*B := by
  rw [← h]; exact mul_le_mul_of_nonneg_right k e
theorem separated (r t p : ℝ) (h : 0 < r) (a : r^2*p ≤ t^2) :
    p ≤ (t/r)^2 := by rw [div_pow]; exact residual r (t^2) p h a
theorem neutral (n a b r : ℝ) (h : n≥a-b) (k : 16*(1-r)≤a)
    (l : b≤16*r) : 16*(1-2*r)≤n := by linarith
theorem outer (a b c d e r : ℤ) :
    a*(a+18)+b*(b+14)+c*(c+10)+d*(d+6)+e*(e+2) -
    (b*(b+16)+c*(c+12)+d*(d+8)+e*(e+4)+r^2)
    =a*(a+18)-2*(b+c+d+e)-r^2 := by ring
theorem atomic (j : ℤ) (h : 1 ≤ j) : 9 ≤ j*(j+8) := by nlinarith
theorem uniform (K : ℝ) (h : K ≤ 27/80) : 153/20 ≤ 9-4*K := by linarith
theorem ball : (2:ℝ)*(27/80)/9 < 1/10 := by norm_num
theorem charges : (3:ℤ)^2+4^2-5^2=0 ∧ (3:ℤ)-2*4+5=0 ∧ (2:ℤ)*3+4-2*5=0 := by norm_num
theorem nulls : (-(1:ℤ)-4+1+4=0) ∧ (-(4:ℤ)-1+4+1=0) ∧ (-(2:ℤ)+2-2+2=0) := by norm_num
theorem thin (f : ℝ) : f*(1-f)+f^2=f := by ring
theorem alpha (s A f : ℝ) (h : s^2=f) : (A*s)^2=A^2*f := by rw [mul_pow,h]
theorem gain (e p q : ℝ) (h : 2*e<(q-p)/10) :
    9*(q-p)/10 < q-e-(p+e) := by linarith
theorem box (L : ℤ) : L^4-L^2*(L-1)^2=L^2*(2*L-1) := by ring
theorem susceptibility (f x h : ℝ) (hf : 0<f) :
    -(f*x^2)/2 ≤ h^2/(2*f)-h*x := by
  field_simp
  rw [le_div_iff₀ (by positivity : (0:ℝ)<2*f)]
  nlinarith [sq_nonneg (h-f*x)]
theorem chargeFour (g v : ℝ) : (4*g*v)^4=256*g^4*v^4 := by ring
end Volume
#print axioms Volume.split
#print axioms Volume.dilution
#print axioms Volume.tilt
#print axioms Volume.transfer
#print axioms Volume.residual
#print axioms Volume.schur
#print axioms Volume.level
#print axioms Volume.trial
#print axioms Volume.axial
#print axioms Volume.corner
#print axioms Volume.spectral
#print axioms Volume.separated
#print axioms Volume.neutral
#print axioms Volume.outer
#print axioms Volume.atomic
#print axioms Volume.uniform
#print axioms Volume.ball
#print axioms Volume.charges
#print axioms Volume.nulls
#print axioms Volume.thin
#print axioms Volume.alpha
#print axioms Volume.gain
#print axioms Volume.box
#print axioms Volume.susceptibility
#print axioms Volume.chargeFour
