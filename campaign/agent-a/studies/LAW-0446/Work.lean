import Mathlib
namespace L446

theorem mass (t x m : ℝ) (ht : t ≠ 0) : (t^2)^2*(x+m/t^2)=t^4*x+t^2*m := by field_simp <;> ring
theorem scale (a b : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) :
    (a*b^2)/(a*b)=b := by field_simp <;> ring
theorem three (k h : ℝ) (hk : k ≠ 0) :
    (k^2+h)/k^2=1+h/k^2 := by field_simp
theorem rigidity (k h : ℝ) (hk : k ≠ 0) (e : (k^2+h)/k^2=1) : h=0 := by
  have H := (div_eq_iff (pow_ne_zero 2 hk)).mp e
  linarith
theorem em (n : ℝ) (hn : n ≠ 0) : n^4/n^2=n^2 := by field_simp <;> ring
theorem ratio (a b q d : ℝ) : d*(q+a)-d*(q+b)=d*(a-b) := by ring
theorem universal (a b d : ℝ) (hab : a ≠ b) (h : 1+d*a=1+d*b) : d=0 := by
  have p : d*(a-b)=0 := by linarith
  exact (mul_eq_zero.mp p).resolve_right (sub_ne_zero.mpr hab)
theorem bound (d c z : ℝ) (hc : c ≥ 1/1000) (hz : z>0) (hu : z≤2)
    (he : |d*c/z|≤1/10^14) : |d|≤2/10^11 := by
  rw [abs_div, abs_mul, abs_of_pos hz, abs_of_pos (show 0<c by linarith)] at he
  have H := (div_le_iff₀ hz).mp he
  nlinarith [mul_nonneg (abs_nonneg d) (show 0≤c-1/1000 by linarith)]
theorem deficit (x : ℝ) : (1+x)^2-(1-x)^2=4*x := by ring
theorem boost (x : ℝ) : (1+x)^2-4*x=(1-x)^2 := by ring
theorem tensor (a b : ℝ) (h : a+b=1) (j : -b=1) : a=2 ∧ b= -1 := by
  constructor <;> linarith
theorem dark (x : ℝ) : 2*(1-x)^2 ≥ 0 := by positivity
theorem recoil (m q r : ℝ) : (m+q)*r-m*r=q*r := by ring
theorem cut (s b : ℝ) (hs : s≥ 1/10) (hb : |b|≤1/200) : s/2+b≥9/200 := by
  linarith [(abs_le.mp hb).1]
end L446
#print axioms L446.mass
#print axioms L446.scale
#print axioms L446.three
#print axioms L446.rigidity
#print axioms L446.em
#print axioms L446.ratio
#print axioms L446.universal
#print axioms L446.bound
#print axioms L446.deficit
#print axioms L446.boost
#print axioms L446.tensor
#print axioms L446.dark
#print axioms L446.recoil
#print axioms L446.cut
