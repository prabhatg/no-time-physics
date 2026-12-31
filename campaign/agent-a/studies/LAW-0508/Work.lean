import Mathlib
namespace L508

theorem transfer (M S P v F C : ℝ)
    (hs : 2*M^2*S ≤ 1) (hv : v ≤ P^2*S)
    (h : 0 ≤ F) (u : F ≤ C*M) (t : 0 ≤ v) :
    2*v*F^2 ≤ C^2*P^2 := by
  calc
    2*v*F^2 ≤ 2*v*(C*M)^2 := by gcongr
    _ = 2*(C*M)^2*v := by ring
    _ ≤ 2*(C*M)^2*(P^2*S) := by gcongr
    _ = C^2*P^2*(2*M^2*S) := by ring
    _ ≤ C^2*P^2*1 := by gcongr
    _ = _ := by ring

theorem transferNumber (v F C : ℝ)
    (h : 2*v*F^2 ≤ C^2*200^2) (hv : 895/1000 ≤ v)
    (hc : 0 ≤ C) (hu : C ≤ 461/100000000) : F < 69/100000 := by
  by_contra! e
  have a : 2*(895/1000 : ℝ)*(69/100000)^2 ≤ 2*v*F^2 := by gcongr
  have b : C^2*200^2 ≤ (461/100000000 : ℝ)^2*200^2 := by gcongr
  linarith

theorem lifetime (F T : ℝ) (h : F < 69/100000) (t : 0 ≤ T)
    (u : T*(1-F) = 8778/10) : T < 87841/100 := by
  nlinarith

theorem visibility (x : ℝ) (a : 0 ≤ x) (b : x ≤ (200/7457)^2) :
    1 - 1/(1+x)^4 < 29/10000 := by
  have h : (1+x)^4 ≤ (1+(200/7457 : ℝ)^2)^4 := by gcongr
  have hp : 0 < (1+x)^4 := by positivity
  rw [sub_lt_comm, lt_div_iff₀ hp]
  linarith

theorem pair (m x : ℝ) :
    (1+m/2)^2 + (1-m/2)^2 + 2*(1+m/2)*(1-m/2)*x =
    2+2*x + (m^2/2)*(1-x) := by ring

theorem accretive (m x : ℝ) (a : 0 ≤ m) (b : m ≤ 2) (c : x ≤ 1) :
    2+2*x + (m^2/2)*(1-x) ≤ 2*(1+m/2+(1-m/2)*x) := by
  have h : 0 ≤ m*(1-m/2)*(1-x) := mul_nonneg
    (mul_nonneg a (by linarith)) (by linarith)
  linarith

theorem traceSquare (a b s : ℝ) (h : 1 ≤ 2*s*a)
    (u : a^2 ≤ 256*b) : 1 ≤ 1024*s^2*b := by
  have e : (1 : ℝ)^2 ≤ (2*s*a)^2 := by gcongr
  nlinarith [mul_le_mul_of_nonneg_left u (sq_nonneg s)]

theorem alternating (a b c d e f g h s : ℝ) :
    (a+s*e*g)*(d+s*f*h) - (b+s*e*h)*(c+s*f*g) =
    a*d-b*c+s*(a*f*h+d*e*g-b*f*g-c*e*h) := by ring

theorem contact (l r f : ℝ) : r*f-(-l)*f = (l+r)*f := by ring
theorem pole (s : ℝ) (p : s ≠ 0) : -(1/s^2)+(1/s)^2 = 0 := by field_simp <;> ring
theorem sourceBridge (m a b : ℝ) (hm : 0 < m) (ha : 0 ≤ a)
    (hb : 0 ≤ b) : m*a ≤ m*a+m^2*b := by
  exact le_add_of_nonneg_right (mul_nonneg (sq_nonneg m) hb)

theorem normal (p e g h : ℝ) :
    (p+(1-p))*(e+(1-e))*(g+(1-g))*(h+(1-h)) = 1 := by ring
theorem marginal (p e : ℝ) : p*e+(1-p)*e = e := by ring
theorem dark (b a : ℝ) : (1-b)*a+b*0 = (1-b)*a := by ring
theorem indistinguishable (p e a : ℝ) : a*(p*e) = p*(a*e) := by ring

def yieldAt (A B D W v : ℝ) := A*W-B-D*v
theorem width (A B D W U v : ℝ) :
    yieldAt A B D W v - yieldAt A B D U v = A*(W-U) := by
  unfold yieldAt
  ring
theorem speed (A B D W u v : ℝ) :
    yieldAt A B D W u - yieldAt A B D W v = D*(v-u) := by
  unfold yieldAt
  ring
theorem closure (A B D W U u v : ℝ) :
    yieldAt A B D W u + yieldAt A B D U v =
    yieldAt A B D W v + yieldAt A B D U u := by
  unfold yieldAt
  ring
theorem singleSpeed (A B D W v r : ℝ) :
    yieldAt A (B-r*v) (D+r) W v = yieldAt A B D W v := by
  unfold yieldAt
  ring
theorem singleWidth (A B D W v r : ℝ) :
    yieldAt (A+r) (B+r*W) D W v = yieldAt A B D W v := by
  unfold yieldAt
  ring
theorem crossingMargin : (105/1000 : ℝ)/(1001/1000)^2-2/2^27-1/10000-
    2*(102/1000000)/(55/100) > 1/10 := by norm_num
theorem massMargin : ((99/100 : ℝ)/20-2*(9/1000)/(55/100))/(1001/1000) > 1/100 := by norm_num
end L508
#print axioms L508.transfer
#print axioms L508.transferNumber
#print axioms L508.lifetime
#print axioms L508.visibility
#print axioms L508.pair
#print axioms L508.accretive
#print axioms L508.traceSquare
#print axioms L508.alternating
#print axioms L508.contact
#print axioms L508.pole
#print axioms L508.sourceBridge
#print axioms L508.normal
#print axioms L508.marginal
#print axioms L508.dark
#print axioms L508.indistinguishable
#print axioms L508.width
#print axioms L508.speed
#print axioms L508.closure
#print axioms L508.singleSpeed
#print axioms L508.singleWidth
#print axioms L508.crossingMargin
#print axioms L508.massMargin
