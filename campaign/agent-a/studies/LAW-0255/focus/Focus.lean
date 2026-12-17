import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Focus
theorem localBalance (y p a b c : ℝ) :
 32*p*(a+y^3*(1-y^4)/4)+32*b*c-8*(1-y^4)*y^3*p=32*(p*a+b*c) := by ring
theorem monotone (x : ℝ) (h : x^4 ≤ (4/5:ℝ)^4) :
 0 ≤ x^2*(3-7*x^4)/4 := by
 have hn : 0 ≤ 3-7*x^4 := by linarith
 exact div_nonneg (mul_nonneg (sq_nonneg x) hn) (by norm_num)
theorem lead (a b d e : ℝ) :
 a+140*b+(140*d-e) = (a+94*b+94*d-e)+46*(b+d) := by ring
theorem cross (l v y : ℝ) (hl : 0.22038 ≤ l) (hv : 0.01716 ≤ v) (hy : l+46*v≤y) :
 1<y := by linarith
theorem lower (a d y : ℝ) (ha : 1.0595 ≤ a) (hd : d≤0.04426) (hy : a-y ≤ d) :
 1<y := by linarith
theorem upper (a d y : ℝ) (ha : a ≤ 0.8221) (hd : d≤0.01391) (hy : y-a ≤ d) :
 y<1 := by linarith
theorem cutoff (s r R : ℝ) :
 (s^2+r^2-R^2)^2-4*r^2*(s^2-R^2)=(r^2-(s^2-R^2))^2 := by ring
theorem cap (c : ℝ) (h : 0 ≤ c) (hh : c ≤ 1) :
 1-c≤1-c^2 := by nlinarith
theorem radialTail (m b t : ℝ) (h : t*m=b) :
 m^3*t^2/16+b^2*m/8=3*m*b^2/16 := by rw [← h]; ring
theorem bootstrap (m b u r : ℝ) (hn : 0 ≤ u) (hm : u ≤ m) (hr : r*u ≤ b)
 (hp : 0 ≤ r) : r*u^3 ≤ b*m^2 := by
 have h : u^2 ≤ m^2 := by nlinarith
 calc
  r*u^3 = r*u*u^2 := by ring
  _ ≤ r*u*m^2 := mul_le_mul_of_nonneg_left h (mul_nonneg hp hn)
  _ ≤ b*m^2 := mul_le_mul_of_nonneg_right hr (sq_nonneg m)
end Focus
#print axioms Focus.localBalance
#print axioms Focus.monotone
#print axioms Focus.lead
#print axioms Focus.cross
#print axioms Focus.lower
#print axioms Focus.upper
#print axioms Focus.cutoff
#print axioms Focus.cap
#print axioms Focus.radialTail
#print axioms Focus.bootstrap
namespace Focus
theorem traceVirial (y p g a b : ℝ) :
  4-(4*(1-y^4)^2-32*p^2+32*b)=4*y^8 +
   32*((p^2+y*(a+y^3*(1-y^4)/4-g*p))-(y*a+b))+32*g*y*p := by ring
theorem moments (P G m n D : ℝ) (h : P-G+4*(m-n)=D) :
  P+G+1-2*m+n=1+2*G+5*n-6*m+D := by linear_combination h
theorem averageTrace (P G m n D : ℝ) (h : P-G+4*(m-n)=D) :
  4*(1-2*m+n)-2*P+2*G=4-4*n-2*D := by linear_combination -2*h
theorem dutyIneq (M N F c L : ℝ) (h : (M-c)^2 ≤ F*(N-2*c*M+c^2))
   (hm : L≤M) (hc : c≤L) (hf : 0≤F) (hp : 0≤c) :
   (L-c)^2 ≤ F*(N-2*c*L+c^2) := by
 have ha : 0≤2*c*(M-L) := by
   exact mul_nonneg (by positivity) (by linarith)
 have hb := mul_nonneg hf ha
 nlinarith [mul_nonneg (show 0≤M-L by linarith) (show 0≤M+L-2*c by linarith)]
theorem radiation (M F : ℝ) (hm : 5/6≤M) (hf : 0≤F)
  (h : (M-1/16)^2 ≤ F*(1-2*(1/16)*M+(1/16)^2)) :
  1369/2073≤F := by
  have t := dutyIneq M 1 F (1/16) (5/6) h hm (by norm_num) hf (by norm_num)
  linarith
theorem dust (M F : ℝ) (hm : 5/8≤M) (hf : 0≤F)
  (h : (M-1/16)^2 ≤ F*(3/4-2*(1/16)*M+(1/16)^2)) :
  81/173≤F := by
  have t := dutyIneq M (3/4) F (1/16) (5/8) h hm (by norm_num) hf (by norm_num)
  linarith
end Focus
#print axioms Focus.traceVirial
#print axioms Focus.moments
#print axioms Focus.averageTrace
#print axioms Focus.dutyIneq
#print axioms Focus.radiation
#print axioms Focus.dust
