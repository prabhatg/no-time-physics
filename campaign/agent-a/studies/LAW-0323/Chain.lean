import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Matrix Finset
namespace Chain
variable {ι : Type} [Fintype ι] [DecidableEq ι]
theorem series (C : Matrix ι ι ℝ) (n : ℕ) (nil : C^n=0) (t : ℝ) :
    (∑ i ∈ range n, (-t)^i • C^(i+1)) * (1+t • C)=C := by
  let X := (-t) • C
  have hx : X^n=0 := by unfold X;rw [smul_pow,nil,smul_zero]
  have h : 1+t • C = -(X-1) := by unfold X;rw [neg_smul];abel
  have s : (∑ i ∈ range n, (-t)^i • C^(i+1)) = C*(∑ i ∈ range n,X^i) := by
    rw [Finset.mul_sum]
    apply sum_congr rfl
    intro i _
    unfold X
    rw [smul_pow,Matrix.mul_smul,pow_succ']
  rw [s,h,mul_neg,mul_assoc,geom_sum_mul,hx,zero_sub,mul_neg,mul_one,neg_neg]

theorem expansion (C R : Matrix ι ι ℝ) (n : ℕ) (nil : C^n=0) (t : ℝ)
    (inv : (1+t • C)*R=1) :
    (1/2:ℝ) • (C*R)=(1/2:ℝ) • ∑ i ∈ range n,(-t)^i • C^(i+1) := by
  have h := congrArg (fun A => A*R) (series C n nil t)
  dsimp at h
  rw [mul_assoc, inv, mul_one] at h
  rw [h]

theorem relabel (C D : Matrix ι ι ℝ) (f : ι ≃ ι) (n : ℕ) (t : ℝ)
    (h : ∀ k, k<n → ∀ i j,(C^(k+1)) i j=(D^(k+1)) (f i) (f j)) (i j : ι) :
    ((1/2:ℝ) • ∑ k ∈ range n,(-t)^k • C^(k+1)) i j =
    ((1/2:ℝ) • ∑ k ∈ range n,(-t)^k • D^(k+1)) (f i) (f j) := by
  simp only [Matrix.smul_apply,Matrix.sum_apply]
  congr 1
  apply sum_congr rfl
  intro k hk
  rw [h k (mem_range.mp hk) i j]

theorem square (D : Matrix ι ι ℝ) (sk : Dᵀ = -D) :
    (1+Dᵀ*D).det = (1+D).det^2 := by
  have h : 1+Dᵀ*D = (1+D)ᵀ*(1+D) := by
    rw [transpose_add,transpose_one,add_mul,one_mul,mul_add,mul_one,sk]
    abel
  rw [h,det_mul,det_transpose,pow_two]
theorem skewLog (D : Matrix ι ι ℝ) (sk : Dᵀ = -D) :
    Real.log (1+Dᵀ*D).det / 2 = Real.log (1+D).det := by
  rw [square D sk,Real.log_pow];norm_num
end Chain
#print axioms Chain.series
#print axioms Chain.expansion
#print axioms Chain.relabel
#print axioms Chain.square
#print axioms Chain.skewLog
