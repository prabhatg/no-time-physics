import Mathlib
namespace L432

theorem outside (n : ℝ) (h : 0 < n) : (n/3)^2 < n^2/3 ∧ (n/3)^2 < n^2 := by
  constructor <;> nlinarith [sq_pos_of_pos h]

theorem twoHops : (2:ℚ)^2/9 < 4/3 ∧ (1:ℚ)/3 > 0 := by norm_num

theorem groupBound (x y z : ℝ) :
    3*((1-x^2)+(1-y^2)+(1-z^2)) ≤ 9-(x+y+z)^2 := by
  nlinarith [sq_nonneg (x-y),sq_nonneg (y-z),sq_nonneg (z-x)]

theorem midpoint (x y a b : ℝ) :
    (x + b - b/2) - (x-a/2) = (a+b)/2 ∧
    (x + b - b/2) - (x-a/2) + y = (a+b)/2 + y := by
  constructor <;> ring

theorem paired (a b q : ℝ)
    (h : a*b = 1) (hq : a^2+b^2=2*q) :
    (a-b)^2=2*(q-1) := by nlinarith

theorem twoRoots (x y : ℝ) (hx : 2*x = -1) (hy : 4*y^2 = 3) :
    (1+x+x)^2+(y-y)^2=0 ∧ x^2+y^2=1 := by
  have e : x = -1/2 := by linarith
  rw [e]
  constructor <;> nlinarith

theorem oneHop (s : ℝ) (hs : s=0 ∨ s=1) :
    ((1-s)*0 + s*1)^2 = s ∧ s*(1-s)=0 := by
  rcases hs with h | h <;> subst s <;> norm_num

def pass (p a b : ℝ) := (1-p)*a + p*b
theorem response (p q a b : ℝ) :
    pass p a b - pass q a b = (p-q)*(b-a) := by
  unfold pass
  ring

def chain (p a b : ℝ) : ℕ → ℝ
  | 0 => p
  | n+1 => pass (chain p a b n) a b

theorem contrast (a b : ℝ) (n : ℕ) :
    chain 1 a b n - chain 0 a b n = (b-a)^n := by
  induction n with
  | zero => simp [chain]
  | succ n ih =>
    rw [chain,chain,response,ih,pow_succ]

theorem fullRelay (n : ℕ) :
    chain 1 0 1 n - chain 0 0 1 n = 1 := by
  rw [contrast]
  simp

theorem cut (a : ℝ) (n : ℕ) :
    chain 1 a a (n+1) - chain 0 a a (n+1) = 0 := by
  rw [contrast, sub_self, pow_succ, mul_zero]

theorem budget (n m prob : ℝ) (hn : 0 < n) (h : n*prob ≤ m) :
    prob ≤ m/n := (le_div_iff₀ hn).mpr (by linarith)

theorem detuning (x : ℝ) :
    1 - ((1+2*x)/3)^2 = 4*(1-x)*(2+x)/9 := by ring

theorem productInterval (r : ℝ) (hr : 0 < r) :
    2*((r+2)/(2*(r+1)))^4 - 1/(r+1)^4 > (1:ℝ)/10 := by
  have hp : 0 < r+1 := by linarith
  have e : 2*((r+2)/(2*r+2))^4 - 1/(r+1)^4 =
      ((r+2)^4-8)/(8*(r+1)^4) := by
    rw [show 2*r+2 = 2*(r+1) by ring, div_pow, mul_pow]
    field_simp
    <;> ring
  rw [e]
  apply (lt_div_iff₀ (by positivity : 0 < 8*(r+1)^4)).mpr
  nlinarith [sq_nonneg r, pow_pos hr 3, pow_pos hr 4]

end L432
#print axioms L432.outside
#print axioms L432.twoHops
#print axioms L432.groupBound
#print axioms L432.midpoint
#print axioms L432.paired
#print axioms L432.twoRoots
#print axioms L432.oneHop
#print axioms L432.response
#print axioms L432.contrast
#print axioms L432.fullRelay
#print axioms L432.cut
#print axioms L432.budget
#print axioms L432.detuning
#print axioms L432.productInterval
