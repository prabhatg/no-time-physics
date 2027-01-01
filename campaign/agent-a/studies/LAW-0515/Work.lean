import Mathlib
namespace L515

def edge (r c d : ℝ) := r+d-c
def loop (a b c d : ℝ) := a+b-c-d

theorem absorb (r u v c d f g : ℝ) :
    edge r c d + (g-v) - (f-u) = edge (r+u-v) (c+f) (d+g) := by
  unfold edge
  ring

theorem epoch (h s t : ℝ) : (h-t)-(h-s)=s-t := by ring

theorem cancel (o n w x y z : ℝ) :
    loop (edge o w x) (edge n x z) (edge n w y) (edge o y z) = 0 := by
  unfold loop edge
  ring

theorem lift (a b c d : ℝ) (h : loop a b c d = 0) :
    ∃ w x y z : ℝ, edge 0 w x=a ∧ edge 0 x z=b ∧ edge 0 w y=c ∧ edge 0 y z=d := by
  refine ⟨0,a,c,a+b,?_⟩
  unfold loop at h
  unfold edge
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  · linarith

theorem split (a b c d : ℝ) :
    ∃ w x y z v : ℝ, edge 0 w x=a ∧ edge 0 x z=b ∧ edge 0 v y=c ∧ edge 0 y z=d := by
  refine ⟨0,a,a+b-d,a+b,a+b-d-c,?_⟩
  unfold edge
  exact ⟨by ring, by ring, by ring, by ring⟩

theorem moving (o n w x y z p q : ℝ) :
    loop (edge o w x-p) (edge n x z) (edge n w y-q) (edge o y z) = q-p := by
  unfold loop edge
  ring

theorem logtarget (x o n : ℝ) (hx : 0 < x) (ho : 0 < o) (hn : 0 < n) :
    Real.log (x/n)-Real.log (x/o) = Real.log (o/n) := by
  rw [Real.log_div hx.ne' hn.ne', Real.log_div hx.ne' ho.ne', Real.log_div ho.ne' hn.ne']
  ring

theorem absorber (p q r : ℝ) : p*r - q*r = (p-1)*r - (q-1)*r := by ring
theorem profile (z f : ℝ) : (1+z)*f+(1-f) = 1+z*f := by ring
theorem leakage (a b c d t : ℝ) (ha : |a| ≤ t) (hb : |b| ≤ t)
    (hc : |c| ≤ t) (hd : |d| ≤ t) : |loop a b c d| ≤ 4*t := by
  unfold loop
  rw [abs_le] at *
  constructor <;> linarith
theorem lower (l h : ℝ) (hl : 0 < l) (hl' : l ≤ 133) (hh : 156 ≤ h) :
    (156:ℝ)/133 ≤ h/l := by
  rw [div_le_div_iff₀ (by norm_num : (0:ℝ)<133) hl]
  linarith
theorem common (a b c d k m : ℝ) :
    (a+k-(b+m))-(c+k-(d+m)) = a-b-(c-d) := by ring
theorem pump (n e g : ℝ) : n*e + (g-1)*n*e = g*n*e := by ring
theorem partition (x y : ℝ) : Real.exp (x+y)=Real.exp x*Real.exp y := Real.exp_add _ _
theorem counting (q : ℝ) (hq : q ≠ 0) : (1/q)*(1-1/q)=(q-1)/q^2 := by
  simp only [div_eq_mul_inv, inv_pow]
  have h : q * q⁻¹ = 1 := mul_inv_cancel₀ hq
  linear_combination -q⁻¹ * h
theorem support (g : ℝ) (h : 1 < g) : 0 < g-1 := by linarith
#print axioms absorb
#print axioms epoch
#print axioms cancel
#print axioms lift
#print axioms split
#print axioms moving
#print axioms logtarget
#print axioms absorber
#print axioms profile
#print axioms leakage
#print axioms lower
#print axioms common
#print axioms pump
#print axioms partition
#print axioms counting
#print axioms support
end L515
