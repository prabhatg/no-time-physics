import Mathlib
namespace L466

theorem vertex (d a p j : ℝ) : (d+p*j)-p*(a+j)=d-p*a := by ring

theorem count (R b m e q f p a : ℝ) (h : R*b*m=e*q) (g : q=f*(p*a)) :
    R*b*m=e*f*p*a := by rw [h,g]; ring

theorem sextic (x y : ℝ) (h : 3*y^2=2*x^2) :
    (2*y)^2*3=8*x^2 := by linear_combination 4*h

theorem chem (q y m : ℝ) (hq : 0 < q) (a : q*y ≤ m) (b : m ≤ q*y) :
    y=m/q := (eq_div_iff hq.ne').mpr (by linarith)

theorem allowedGap (x y m : ℝ) (a : 2*y ≤ m) (b : m ≤ 2*x) :
    y ≤ x := by linarith

theorem contact (m e f : ℝ) (a : 0 < m) (b : f ≤ e) :
    0 < (m+e)^2-f^2 ∨ f < 0 := by
  by_cases h : f < 0
  · exact Or.inr h
  · left
    rw [sq_sub_sq]
    exact mul_pos (by linarith) (by linarith)

theorem responseFloor (x : ℝ) :
    37*(4*(27*x^2+77))-12*(333*x^2+869)=968 := by ring

theorem ceiling (x : ℝ) :
    79*(4*(27*x^2+77)) ≤ 28*(333*x^2+869) := by nlinarith [sq_nonneg x]

theorem pulseFloor (a b c k j : ℝ) (prior : c*a ≤ b) (lo : c ≤ k)
    (pos : 0 ≤ j) : c*(a+j) ≤ b+k*j := by
  rw [mul_add]
  exact add_le_add prior (mul_le_mul_of_nonneg_right lo pos)

theorem average (c a b t : ℝ) (prior : c*a ≤ b) (h : t ≤ 1) :
    c*a ≤ (1-t)*b+t*(c*a) := by nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr prior)]

theorem upperBudget (f p e a m : ℝ) (h : f ≤ 1) (he : 0 ≤ p*e)
    (ha : 0 ≤ a) (hm : p*e ≤ m) : e*f*p*a ≤ m*a := by
  apply mul_le_mul_of_nonneg_right _ ha
  nlinarith [mul_nonneg (sub_nonneg.mpr h) he]

theorem limit (R b a c m : ℝ) (h : R*b ≤ m*a) (u : c*a ≤ b)
    (r : 0 ≤ R) (p : 0 < a) : R*c ≤ m := by
  apply le_of_mul_le_mul_right _ p
  rw [mul_assoc]
  exact (mul_le_mul_of_nonneg_left u r).trans h

theorem exclusion (R : ℝ) (h : 526/100 ≤ R) (u : R*(12/37) ≤ 123/100) :
    False := by linarith

theorem reversal (P N b c R u : ℝ) (h : c*P-N ≤ b) (k : R*b ≤ u*(P-N))
    (r : 0 ≤ R) : (R*c-u)*P ≤ (R-u)*N := by
  linarith [mul_le_mul_of_nonneg_left h r]

theorem zeroCP (a b : ℝ) : a^2+b^2 = a^2+(-b)^2 := by ring

theorem positiveFree (a b : ℝ) :
    216*(59*a^2/27-7*a*b/27+79*b^2/216)=
    (79*b-28*a)^2/79+36504*a^2/79 := by ring

theorem heat (j s u v : ℝ) (a : 0 ≤ j) (b : 0 ≤ s) :
    -j*u^2-s*v^2 ≤ 0 := by
  nlinarith [mul_nonneg a (sq_nonneg u), mul_nonneg b (sq_nonneg v)]

theorem sphaleron (a b : ℝ) (h : 79*b=28*a) : 79*(a-b)=51*a := by linarith

theorem residual (a b j : ℝ) : (a+j)-(b+j)=a-b := by ring

theorem late (a b h : ℝ) (l : a-b=h) :
    148*a+17*b=165*a-17*h := by linarith

theorem washout (a b : ℝ) (v : 148*a+17*b=0) (s : 79*b=28*a) :
    a=0 ∧ b=0 := by constructor <;> linarith

theorem timing (a b k r : ℝ) (h : a=1-r) (g : b=k-r) :
    a*k-b=r*(1-k) := by rw [h,g]; ring

theorem perturb (u v c p n : ℝ) :
    (u-v)*(c*p-n)-(c*u-v)*(p-n)=(1-c)*(p*v-n*u) := by ring

theorem threshold (p d x t : ℝ) (h : 2*d*t=(p+2*x)^2-d^2) :
    d^2+2*d*t=(p+2*x)^2 := by linarith
end L466
#print axioms L466.vertex
#print axioms L466.count
#print axioms L466.sextic
#print axioms L466.chem
#print axioms L466.allowedGap
#print axioms L466.contact
#print axioms L466.responseFloor
#print axioms L466.ceiling
#print axioms L466.pulseFloor
#print axioms L466.average
#print axioms L466.upperBudget
#print axioms L466.limit
#print axioms L466.exclusion
#print axioms L466.reversal
#print axioms L466.zeroCP
#print axioms L466.positiveFree
#print axioms L466.heat
#print axioms L466.sphaleron
#print axioms L466.residual
#print axioms L466.late
#print axioms L466.washout
#print axioms L466.timing
#print axioms L466.perturb
#print axioms L466.threshold
