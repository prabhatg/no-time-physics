import Mathlib
namespace L420

-- The Ward argument has already been projected onto one nonzero momentum transfer.
theorem connected (a b q : ℝ) (hw : a*q-b*q=0) (hq : q ≠ 0) : a=b := by
  have h : (a-b)*q=0 := by rw [sub_mul]; exact hw
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hq)

theorem cone (a : ℝ) (ha : 0 ≤ a) :
    (1+(1-a)/(1+a))*(1+a)=2 := by
  have hn : 1+a ≠ 0 := by linarith
  field_simp
  ring

theorem staticSign (k : ℝ) (hk : 0 < k) : 0 < k-Real.sin k :=
  sub_pos.mpr (Real.sin_lt hk)

theorem scaledBand (k l : ℝ) (h : k ≤ l) :
    k - Real.sin k ≤ l - Real.sin l := by
  have hd : ∀ x : ℝ, HasDerivAt (fun z : ℝ => z - Real.sin z) (1 - Real.cos x) x :=
    fun x => (hasDerivAt_id' x).sub (Real.hasDerivAt_sin x)
  have hm : Monotone (fun z : ℝ => z - Real.sin z) := by
    apply monotone_of_deriv_nonneg (fun x => (hd x).differentiableAt)
    intro x
    rw [(hd x).deriv]
    exact sub_nonneg.mpr (Real.cos_le_one x)
  exact hm h

theorem projected (a b u v q : ℝ) :
    (a-q*u)-(b-q*v)=(a-b)-q*(u-v) := by ring

theorem twoScale (a b h : ℝ) (hh : 1 ≤ h)
    (hb : 0 ≤ b) (hu : b ≤ h^2*a) :
    (1-1/h)*a ≤ a-b/h^3 ∧ a-b/h^3 ≤ a := by
  have hp : 0 < h := by linarith
  constructor
  · have ht : b / h^3 ≤ (h^2*a)/h^3 :=
      div_le_div_of_nonneg_right hu (by positivity)
    have he : h^2*a/h^3 = 1/h*a := by field_simp; ring
    rw [he] at ht
    linarith
  · exact sub_le_self _ (div_nonneg hb (by positivity))

theorem cancelNewton (d e const q : ℝ) :
    (d+(1-q)*const)-(e+(1-q)*const)=d-e := by ring

theorem telescope (f : ℕ → ℝ) (n : ℕ) :
    ∑ j ∈ Finset.range n, (f j - f (j+1)) = f 0 - f n := by
  induction n with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; ring

theorem conservation (x t : ℝ) :
    t*x^2+x*(-t*x)=0 ∧ t*(-t*x)+x*t^2=0 ∧ x^2-t^2=(x-t)*(x+t) := by
  constructor
  · ring
  · constructor <;> ring

theorem supportAverage {ι : Type} [Fintype ι] (a b : ι → ℝ) :
    (∑ i, ∑ j, a i * b j) = (∑ i, a i)*(∑ j, b j) := by
  simp only [Finset.sum_mul, Finset.mul_sum]
  exact Finset.sum_comm

theorem instrument (auto cross delay : ℝ) :
    (auto-delay*cross)-(cross-delay*auto)=(1+delay)*(auto-cross) := by ring

theorem gainDegeneracy (s t a b : ℝ) (h : a^2*s=b^2*t) (w : ℝ) :
    w*a^2*s=w*b^2*t := by linear_combination w*h

end L420
#print axioms L420.connected
#print axioms L420.cone
#print axioms L420.staticSign
#print axioms L420.scaledBand
#print axioms L420.projected
#print axioms L420.twoScale
#print axioms L420.cancelNewton
#print axioms L420.telescope
#print axioms L420.conservation
#print axioms L420.supportAverage
#print axioms L420.instrument
#print axioms L420.gainDegeneracy
