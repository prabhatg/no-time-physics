import Mathlib

noncomputable section
namespace L390

theorem passive (c s x y : ℝ) (h : c^2+s^2=1) :
    (c*x-s*y)^2+(s*x+c*y)^2=x^2+y^2 := by
  calc
    _ = (c^2+s^2)*(x^2+y^2) := by ring
    _ = _ := by rw [h, one_mul]

theorem split (b a E : ℝ) (h : b*a^2=1) : b*(a^2*E)=E := by
  rw [← mul_assoc,h,one_mul]

theorem optical (c s : ℝ) (h : c^2+s^2=1) :
    2*(1-c)=(1-c)^2+s^2 := by nlinarith

theorem uniformCut (total take give port : ℕ → ℝ)
    (budget : ℝ) (start : total 0 ≤ budget)
    (step : ∀ i, total (i+1) = total i - take i + give i)
    (loss : ∀ i, give i ≤ take i)
    (other : ∀ i, port i ≤ total i) (n : ℕ) :
    port n ≤ budget := by
  apply le_trans (other n)
  induction n with
  | zero => exact start
  | succ i ih =>
    rw [step i]
    linarith [loss i]

theorem bins (p : ℝ) (h : 0 ≤ p) (mass : ∀ n : ℕ, (n : ℝ)*p ≤ 1) :
    p = 0 := by
  by_contra hn
  have hp : 0 < p := lt_of_le_of_ne h (Ne.symm hn)
  obtain ⟨n, hi⟩ := exists_nat_gt (1/p)
  exact (not_lt_of_ge (mass n)) ((div_lt_iff₀ hp).mp hi)

theorem recoil (z u v : ℝ) (hz : 0 < z) :
    ((z^2+u-v)/(2*z))^2-u = ((z^2+v-u)/(2*z))^2-v := by
  field_simp
  ring

theorem blocking (a : ℝ) (l : 0 < a) (r : a < 1) : a^2 < a := by
  nlinarith [mul_pos l (sub_pos.mpr r)]

#print axioms passive
#print axioms split
#print axioms optical
#print axioms uniformCut
#print axioms bins
#print axioms recoil
#print axioms blocking
end L390
