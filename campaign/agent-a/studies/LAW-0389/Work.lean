import Mathlib

noncomputable section
namespace L389
variable {ι : Type} [Fintype ι]

theorem tangent (x y : ℝ) :
    Real.exp y * (x-y+1) ≤ Real.exp x := by
  calc
    _ ≤ Real.exp y * Real.exp (x-y) :=
      mul_le_mul_of_nonneg_left (Real.add_one_le_exp _) (Real.exp_pos _).le
    _ = Real.exp x := by rw [← Real.exp_add, show y+(x-y)=x by ring]

theorem jensen (w m : ι → ℝ) (R b : ℝ) (hw : ∀ i, 0 ≤ w i)
    (hn : ∑ i, w i = 1) (hb : ∑ i, w i * m i = b) :
    Real.exp (-R*b) ≤ ∑ i, w i * Real.exp (-R*m i) := by
  have h : ∑ i, w i * (-R*m i - -R*b + 1) = 1 := by
    simp only [mul_add, mul_sub, mul_one, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    have e : ∑ i, w i * (-R*m i) = -R*b := by
      calc
        _ = ∑ i, -R*(w i*m i) := Finset.sum_congr rfl fun i _ => by ring
        _ = -R*b := by rw [← Finset.mul_sum, hb]
    rw [e, ← Finset.sum_mul, hn]
    ring
  calc
    _ = Real.exp (-R*b) * (∑ i, w i * (-R*m i - -R*b + 1)) := by rw [h, mul_one]
    _ = ∑ i, w i * (Real.exp (-R*b) * (-R*m i - -R*b + 1)) := by
      rw [Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => by ring
    _ ≤ _ := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (tangent _ _) (hw i)

theorem upper (w m : ι → ℝ) (R a : ℝ) (hr : 0 ≤ R) (hw : ∀ i, 0 ≤ w i)
    (hn : ∑ i, w i = 1) (ha : ∀ i, a ≤ m i) :
    (∑ i, w i * Real.exp (-R*m i)) ≤ Real.exp (-R*a) := by
  calc
    _ ≤ ∑ i, w i * Real.exp (-R*a) := Finset.sum_le_sum fun i _ =>
      mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr
        (mul_le_mul_of_nonpos_left (ha i) (neg_nonpos.mpr hr))) (hw i)
    _ = _ := by rw [← Finset.sum_mul, hn, one_mul]

def Q (a : ℝ) (v : ℕ → ℝ) (i : ℕ) := v (i+1)-a*v i

theorem jacobi (a : ℝ) (v : ℕ → ℝ) (i : ℕ) :
    Q a v i - a * Q a v (i+1) =
    (1+a^2)*v (i+1)-a*v i-a*v (i+2) := by
  unfold Q
  ring

theorem boundary (a : ℝ) (v : ℕ → ℝ) :
    -a * Q a v 0 = a^2*v 0-a*v 1 := by unfold Q; ring

theorem zeroMode (a : ℝ) (i : ℕ) : Q a (fun n => a^n) i = 0 := by
  change a^(i+1)-a*a^i=0
  rw [pow_succ]
  ring

theorem energy (a : ℝ) (v : ℕ → ℝ) (n : ℕ) :
    0 ≤ ∑ i ∈ Finset.range n, (Q a v i)^2 :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem finiteGram (a : ℝ) (u v : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, Q a u i * Q a v i) =
    (∑ i ∈ Finset.range n, u (i+1) * Q a v i) -
    (∑ i ∈ Finset.range n, u i * (a * Q a v i)) := by
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold Q
  ring

theorem tree (x y k a : ℝ) (ha : a*k=1) :
    (y-a*(k*x))^2 = (y-x)^2 := by rw [← mul_assoc, ha, one_mul]

theorem flux (u d w v : ℝ) (h : u*w=d*v) : u*w-d*v=0 := sub_eq_zero.mpr h

theorem recoil (M N s : ℝ) (hM : 0 < M) (hN : 0 < N) :
    (M^2-N^2-s)/(2*N) - (M^2-N^2+s)/(2*M) =
    (M+N)*((M-N)^2-s)/(2*M*N) := by
  field_simp
  ring

#print axioms tangent
#print axioms jensen
#print axioms upper
#print axioms jacobi
#print axioms boundary
#print axioms zeroMode
#print axioms energy
#print axioms finiteGram
#print axioms tree
#print axioms flux
#print axioms recoil
end L389
