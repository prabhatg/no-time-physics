import Mathlib.Analysis.SpecialFunctions.Integrals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Real Finset
noncomputable section
namespace Pulse

-- A point of positive null momentum can fill at most one radial log band.
def band (a b r : ℝ) := max b r - max a r
theorem shell (a b r : ℝ) (h : a ≤ b) : 0 ≤ band a b r ∧ band a b r ≤ b-a := by
  unfold band
  constructor
  · exact sub_nonneg.mpr (max_le_max h le_rfl)
  · rcases le_total r a with ra|ar
    · rw [max_eq_left ra, max_eq_left (ra.trans h)]
    · rw [max_eq_right ar]
      rcases le_total r b with rb|br
      · rw [max_eq_left rb]; linarith
      · rw [max_eq_right br]; linarith

theorem energy {ι : Type} (I : Finset ι) (e r : ι → ℝ) (a b B : ℝ)
    (h : a≤b) (p : ∀ i ∈ I, 0 ≤ e i) (c : ∑ i ∈ I, e i ≤ B) :
    ∑ i ∈ I, e i * band a b (r i) ≤ B*(b-a) := by
  calc
    _ ≤ ∑ i ∈ I, e i*(b-a) := sum_le_sum fun i hi =>
      mul_le_mul_of_nonneg_left (shell a b _ h).2 (p i hi)
    _ ≤ _ := by rw [←sum_mul]; exact mul_le_mul_of_nonneg_right c (sub_nonneg.mpr h)

theorem arc {ι : Type} (I : Finset ι) (w t : ι → ℝ) (a : ℝ)
    (p : ∀ i ∈ I, 0≤w i) (q : ∑ i ∈ I, w i=1)
    (h : ∀ i ∈ I, |t i|≤a) (b : a≤π) :
    cos a ≤ ∑ i ∈ I, w i*cos (t i) := by
  calc
    _ = ∑ i ∈ I, w i*cos a := by rw [← sum_mul,q,one_mul]
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      apply mul_le_mul_of_nonneg_left _ (p i hi)
      rw [← Real.cos_abs (t i)]
      exact Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) b (h i hi)

theorem distinguish (a c d : ℝ) (ha : 0≤a) (hb : a≤π/2)
    (hc : cos a≤c) (hd : d^2+c^2≤1) : d ≤ sin a := by
  have p := Real.cos_nonneg_of_mem_Icc (show a ∈ Set.Icc (-(π/2)) (π/2) from
    ⟨by linarith,hb⟩)
  have q := Real.sin_nonneg_of_nonneg_of_le_pi ha (by linarith)
  nlinarith [Real.sin_sq_add_cos_sq a, mul_nonneg (sub_nonneg.mpr hc)
    (add_nonneg (p.trans hc) p)]

theorem exclude (x a d : ℝ) (hx : x ∈ Set.Icc (-(π/2)) (π/2))
    (ha : a ∈ Set.Icc (-(π/2)) (π/2)) (r : sin x≤d) (s : d≤sin a) :
    x ≤ a := by
  by_contra! e
  exact (not_lt_of_ge (r.trans s)) (Real.strictMonoOn_sin ha hx e)

theorem budget (x k B E : ℝ) (h : 0<x)
    (q : x*E ≤ x*(k*(E+B))) : E ≤ k*(E+B) :=
  le_of_mul_le_mul_left q h

theorem half (B E : ℝ) (h : E≤1/2*(E+B)) : E≤B := by linarith

theorem reversible (s h : Bool) : xor s (xor s h)=h := by cases s <;> cases h <;> rfl

theorem copied (G E p L z m : ℝ) :
    (G/2)*(E*z+E*z)*p*L*m = G*E*p*L*z*m := by ring

theorem parked (E B q : ℝ) :
    (E+q)+(B-q)=E+B := by ring

theorem randomize (u v : ℝ) (j : Bool) :
    ((if xor j false then v else u)+(if xor j true then v else u))/2 =
    (u+v)/2 := by cases j <;> simp [add_comm]

-- Any binary effect on two purifications. a,b are its two probabilities,
-- c a lower bound on their real overlap, u,v the two Cauchy bounds.
theorem contraction (a b c u v : ℝ) (h : 0≤c) (q : c≤u+v)
    (ha : 0≤a) (hb : b≤1) (hc : 0≤b) (hd : a≤1)
    (p : u^2=a*b) (r : v^2=(1-a)*(1-b)) :
    (a-b)^2+c^2≤1 := by
  have e : c^2 ≤ (u+v)^2 := by nlinarith
  have f : 0 ≤ (a+b-2*a*b)^2 - (2*u*v)^2 := by
    rw [show (2*u*v)^2=4*u^2*v^2 by ring,p,r]
    convert sq_nonneg (a-b) using 1
    ring
  have g : 0 ≤ a+b-2*a*b := by
    nlinarith [mul_nonneg ha (sub_nonneg.mpr hb),mul_nonneg hc (sub_nonneg.mpr hd)]
  have t : 2*u*v ≤ a+b-2*a*b := by nlinarith
  have eq : 1-(a-b)^2-(u+v)^2 = (u-v)^2-(a+b-1)^2 := by nlinarith
  have z : (a+b-1)^2 ≤ (u-v)^2 := by
    have h1 : (a+b-1)^2 = (u-v)^2*(u+v)^2 := by
        rw [← mul_pow,show (u-v)*(u+v)=a+b-1 by nlinarith]
    rw [h1]
    exact mul_le_of_le_one_right (sq_nonneg _) (by nlinarith)
  linarith

theorem separable (x y u v : ℝ) (a : x^2+y^2≤1) (b : u^2+v^2≤1) :
    |x*u|+|y*v|≤1 := by
  rw [abs_mul,abs_mul]
  nlinarith [sq_nonneg (|x|-|u|), sq_nonneg (|y|-|v|),
    sq_abs x,sq_abs y,sq_abs u,sq_abs v]

theorem eraser (A B V s c l : ℝ) (ha : |A| ≤ l) (hb : |B| ≤ l)
    (eq : 4*V*s=A+B) (sq : l^2=4*c) : V^2*s^2≤c := by
  have p := abs_le.mp ha
  have q := abs_le.mp hb
  have r : -(2*l) ≤ 4*V*s := by linarith
  have t : 4*V*s ≤ 2*l := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr r) (sub_nonneg.mpr t)]

theorem perfect (V b s : ℝ) (h : V^2*s^2 ≤ b^2*s^2) (a : 0≤b)
    (q : s≠0) : V ≤ b := by
  have t := le_of_mul_le_mul_right h (sq_pos_of_ne_zero q)
  nlinarith

theorem feasibility (U V c s : ℝ) (h : c^2+s^2=1) :
    let L := 1-U^2*c^2
    (L-U^2*s^2)*(L-V^2*s^2)-V^2*c^2*(1-U^2)^2 =
        (1-U^2)*(1-V^2)*L := by
  dsimp
  rw [show s^2=1-c^2 by linarith]
  ring

theorem waist (k h : ℝ) (a : k*h < 2) :
    2*((4-k*h)/(4-2*k*h))-1=1/(1-k*h/2) := by
  have h1 : 4-2*k*h≠0 := by linarith
  have h2 : 1-k*h/2≠0 := by linarith
  have h3 : 2-k*h≠0 := by linarith
  field_simp
  ring

theorem diameter (F T D : ℝ) (p : T≠0) (q : D^2=(2*F-1)*T^2) :
    (D/T)^2=2*F-1 := by rw [div_pow,q,mul_div_cancel_right₀ _ (pow_ne_zero _ p)]

theorem closure (t r h g E : ℝ) (a : t*r^2=4*g*E*h)
    (b : h≠0) : t*r^2/h=4*g*E := by rw [a,mul_div_cancel_right₀ _ b]
#print axioms shell
#print axioms energy
#print axioms arc
#print axioms distinguish
#print axioms exclude
#print axioms budget
#print axioms half
#print axioms reversible
#print axioms copied
#print axioms parked
#print axioms randomize
#print axioms contraction
#print axioms separable
#print axioms eraser
#print axioms perfect
#print axioms feasibility
#print axioms waist
#print axioms diameter
#print axioms closure
end Pulse
