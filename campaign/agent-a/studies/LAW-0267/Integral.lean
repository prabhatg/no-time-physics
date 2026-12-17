import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Data.Real.Archimedean

namespace Area
noncomputable def u (a x : ℝ) := x/(x+a)
noncomputable def v (a x : ℝ) := 1/(x+a)^2
noncomputable def F (a x : ℝ) := (u a x)^2/(2*a)
noncomputable def V (a x : ℝ) := u a x/a^2-v a x
noncomputable def f (a x : ℝ) := x/(x+a)^3

lemma box {a x y : ℝ} (p : 0<a) (h : 0≤x) (d : x≤y) :
    0≤u a x ∧ u a x≤u a y ∧ u a y≤1 ∧ 0≤v a y ∧ v a y≤v a x ∧ v a x≤1/a^2 := by
  have hy : 0≤y := le_trans h d
  unfold u v
  refine ⟨by positivity, ?_, ?_, by positivity, ?_, ?_⟩
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  · rw [div_le_iff₀ (by positivity)]; linarith
  · exact one_div_le_one_div_of_le (by positivity) (by nlinarith)
  · exact one_div_le_one_div_of_le (by positivity) (by nlinarith)

lemma localError {a x y t δ : ℝ} (p : 0<a) (h : 0≤x)
    (l : x≤t) (r : t≤y) (m : y-x≤δ) :
    |(y-x)*f a t-(F a y-F a x)| ≤ δ*(V a y-V a x) := by
  have ht := le_trans h l
  have hy := le_trans ht r
  have d := le_trans l r
  obtain ⟨hx,ux,uy,vy,vx,cap⟩ := box p h d
  obtain ⟨_,lu,_,vt,lv,_⟩ := box p h l
  obtain ⟨ut,ru,_,_,rv,_⟩ := box p ht r
  let b := (u a x+u a y)/2
  let w := 1/((x+a)*(y+a))
  have bw : F a y-F a x=(y-x)*(b*w) := by
    unfold F b w u
    field_simp
    ring
  have w1 : v a y ≤ w := by
    apply one_div_le_one_div_of_le (by positivity)
    nlinarith
  have w2 : w ≤ v a x := by
    apply one_div_le_one_div_of_le (by positivity)
    nlinarith
  have lower : u a x*v a y ≤ b*w :=
    mul_le_mul (by unfold b; linarith) w1 vy (by unfold b; linarith)
  have upper : b*w ≤ u a y*v a x :=
    mul_le_mul (by unfold b; linarith) w2 (by linarith) (by linarith)
  have lower2 := mul_le_mul lu rv vy ut
  have upper2 := mul_le_mul ru lv vt (le_trans ut ru)
  have gap : u a y*v a x-u a x*v a y ≤ V a y-V a x := by
    unfold V
    have q := mul_le_mul_of_nonneg_left cap (sub_nonneg.mpr ux)
    have s := mul_le_mul_of_nonneg_right (le_trans ux uy) (sub_nonneg.mpr vx)
    simp only [div_eq_mul_inv,one_mul] at q ⊢
    linarith
  have ft : f a t=u a t*v a t := by unfold f u v; field_simp; left; ring
  rw [ft,bw,← mul_sub,abs_mul,abs_of_nonneg (sub_nonneg.mpr d)]
  apply mul_le_mul m _ (abs_nonneg _) (by linarith)
  rw [abs_le]; constructor <;> linarith

inductive Tagged (a δ : ℝ) : ℝ → ℝ → ℝ → Prop
  | empty (x : ℝ) : Tagged a δ x x 0
  | step {x y z t total : ℝ} (l : x≤t) (r : t≤y) (m : y-x≤δ)
      (rest : Tagged a δ y z total) : Tagged a δ x z ((y-x)*f a t+total)

lemma sumError {a δ x z s : ℝ} (p : 0<a) (h : 0≤x) (part : Tagged a δ x z s) :
    |s-(F a z-F a x)|≤δ*(V a z-V a x) := by
  induction part with
  | empty => simp
  | step l r m rest ih =>
    have q := localError p h l r m
    have w := ih (le_trans h (le_trans l r))
    rw [abs_le] at q w ⊢
    constructor <;> linarith

lemma tile {a δ : ℝ} (n : ℕ) (x : ℝ) (h : 0≤δ) :
    ∃ s,Tagged a δ x (x+n*δ) s := by
  induction n generalizing x with
  | zero => exact ⟨0,by simpa using Tagged.empty (a:=a) (δ:=δ) x⟩
  | succ n ih =>
    obtain ⟨s,hs⟩ := ih (x+δ)
    rw [show x+↑(n+1)*δ=x+δ+↑n*δ by push_cast; ring]
    exact ⟨_,Tagged.step (le_refl x) (by linarith) (by linarith) hs⟩

theorem existsSums {a δ R : ℝ} (h : 0<δ) (p : 0≤R) :
    ∃ s, Tagged a δ 0 R s := by
  obtain ⟨n,hn⟩ := exists_nat_gt (R/δ)
  have pos : 0<(n:ℝ) := lt_of_le_of_lt (by positivity) hn
  let d := R/(n:ℝ)
  have md : d≤δ := by
    rw [div_lt_iff₀ h] at hn
    unfold d; rw [div_le_iff₀ pos]; nlinarith
  obtain ⟨s,hs⟩ := tile (a:=a) n 0 (show 0≤d by unfold d; positivity)
  rw [show 0+(n:ℝ)*d=R by unfold d; field_simp] at hs
  refine ⟨s,?_⟩
  generalize (0:ℝ)=x at hs ⊢
  clear p hn
  induction hs with
  | empty x => exact Tagged.empty x
  | step l r m _ ih => exact Tagged.step l r (le_trans m md) ih

def Improper (a value : ℝ) :=
  ∀ ε : ℝ, 0<ε → ∃ δ B : ℝ, 0<δ ∧ 0<B ∧
    ∀ R s : ℝ, B≤R → Tagged a δ 0 R s → |s-value|<ε

theorem integral (a : ℝ) (p : 0<a) : Improper a (1/(2*a)) := by
  intro ε e
  refine ⟨ε*a^2/4,2/ε,by positivity,by positivity,?_⟩
  intro R s cut hs
  have h : 0<R := lt_of_lt_of_le (by positivity) cut
  have err := sumError p (le_refl 0) hs
  have zz : F a 0=0 := by simp [F,u]
  have z : V a 0= -(1/a^2) := by simp [V,u,v]
  rw [zz,sub_zero,z] at err
  have vr : V a R≤1/a^2 := by
    obtain ⟨_,_,u1,v0,_,_⟩ := box p (le_refl 0) h.le
    unfold V
    exact (sub_le_self _ v0).trans (div_le_div_of_nonneg_right u1 (by positivity))
  have ee : |s-F a R|≤ε/2 := by
    apply err.trans
    have q := mul_le_mul_of_nonneg_left vr (show 0≤ε*a^2/4 by positivity)
    have j : ε*a^2/4*(1/a^2)=ε/4 := by field_simp; ring
    linarith
  have tiny : 1/(R+a)<ε/2 := by
    rw [div_le_iff₀ e] at cut
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  have tail : 1/(2*a)-F a R=(2*R+a)/(2*(R+a)^2) := by
    unfold F u; field_simp; ring
  have lo : 0≤(2*R+a)/(2*(R+a)^2) := by positivity
  have hi : (2*R+a)/(2*(R+a)^2) ≤ 1/(R+a) := by
    rw [div_le_div_iff₀ (by positivity) (by positivity)]; nlinarith
  rw [abs_le] at ee
  rw [abs_lt]; constructor <;> linarith

theorem resolvent (z m : ℝ) (p : 0<z) (q : 0<m) :
    Improper (z*m^2) (1/(2*(z*m^2))) := integral _ (by positivity)
end Area
#print axioms Area.box
#print axioms Area.localError
#print axioms Area.sumError
#print axioms Area.tile
#print axioms Area.existsSums
#print axioms Area.integral
#print axioms Area.resolvent
