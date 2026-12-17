import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
namespace Tension

-- Each term in the primitive difference quotient approximates t^4 within 4h.
theorem productError (a b u t e h : ℝ)
    (_ha : |a| ≤ 1) (hu : |u| ≤ 1)
    (hab : |a-b| ≤ h) (hut : |u-t| ≤ e) (hb : |b| ≤ 1) :
    |a*u-b*t| ≤ h+e := by
  have h₁ := mul_le_mul hab hu (abs_nonneg _) ((abs_nonneg _).trans hab)
  have h₂ := mul_le_mul hb hut (abs_nonneg _) (by exact (abs_nonneg _).trans hb)
  rw [←abs_mul, mul_one] at h₁
  rw [←abs_mul, one_mul] at h₂
  rw [show a*u-b*t=(a-b)*u+b*(u-t) by ring]
  exact (abs_add_le _ _).trans (add_le_add h₁ h₂)

theorem unitProd {a b : ℝ} (ha : |a| ≤ 1) (hb : |b| ≤ 1) : |a*b| ≤ 1 := by
  rw [abs_mul]
  exact (mul_le_mul ha hb (abs_nonneg _) (by norm_num)).trans (by norm_num)

theorem four (a b c d t h : ℝ)
    (A : |a| ≤ 1) (B : |b| ≤ 1) (C : |c| ≤ 1) (D : |d| ≤ 1)
    (T : |t| ≤ 1) (p : |a-t| ≤ h) (q : |b-t| ≤ h) (r : |c-t| ≤ h)
    (s : |d-t| ≤ h) : |a*(b*(c*d))-t^4| ≤ 4*h := by
  have i := productError c t d t h h C D r s T
  have j := productError b t (c*d) (t*t) (h+h) h B (unitProd C D) q i T
  have k := productError a t (b*(c*d)) (t*(t*t)) (h+(h+h)) h A
    (unitProd B (unitProd C D)) p j T
  rw [show t^4=t*(t*(t*t)) by ring]
  exact k.trans (by linarith)

noncomputable def W (x : ℝ) := x-x^5/5

theorem cell (x y t h : ℝ) (l : -1 ≤ x) (r : y ≤ 1) (a : x ≤ t) (b : t ≤ y)
    (m : y-x ≤ h) : |(y-x)*(1-t^4)-(W y-W x)| ≤ 4*h*(y-x) := by
  have X : |x| ≤ 1 := abs_le.mpr ⟨l,by linarith⟩
  have Y : |y| ≤ 1 := abs_le.mpr ⟨by linarith,r⟩
  have T : |t| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have p : |x-t| ≤ h := abs_le.mpr ⟨by linarith,by linarith⟩
  have q : |y-t| ≤ h := abs_le.mpr ⟨by linarith,by linarith⟩
  let E := (x*(x*(x*x))+y*(x*(x*x))+y*(y*(x*x))+y*(y*(y*x))+y*(y*(y*y)))/5-t^4
  have H : |E| ≤ 4*h := by
    have i := abs_le.mp (four x x x x t h X X X X T p p p p)
    have j := abs_le.mp (four y x x x t h Y X X X T q p p p)
    have k := abs_le.mp (four y y x x t h Y Y X X T q q p p)
    have n := abs_le.mp (four y y y x t h Y Y Y X T q q q p)
    have o := abs_le.mp (four y y y y t h Y Y Y Y T q q q q)
    unfold E
    exact abs_le.mpr ⟨by linarith,by linarith⟩
  rw [show (y-x)*(1-t^4)-(W y-W x)=E*(y-x) by unfold E W;ring,abs_mul,
      abs_of_nonneg (show 0 ≤ y-x by linarith)]
  exact mul_le_mul_of_nonneg_right H (by linarith)

-- Tagged Riemann sums of mesh ≤ h, arbitrary finite length.
inductive Sum (h : ℝ) : ℝ → ℝ → ℝ → Prop where
 | zero (x) : Sum h x x 0
 | step {x y z t s} : Sum h x y s → -1 ≤ y → z ≤ 1 → y ≤ t → t ≤ z →
     z-y ≤ h → Sum h x z (s+(z-y)*(1-t^4))

theorem bound {h x y s : ℝ} (r : Sum h x y s) :
    |s-(W y-W x)| ≤ 4*h*(y-x) := by
  induction r with
  | zero => simp
  | @step y z t s _ l u a b m ih =>
    have H := abs_le.mp (cell y z t h l u a b m)
    have I := abs_le.mp ih
    exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem integral (ε : ℝ) (p : ε>0) : ∃ h : ℝ, h>0 ∧
    ∀ s, Sum h (-1) 1 s → |s-8/5| < ε := by
  refine ⟨ε/16,by linarith,?_⟩
  intro s H
  have q := bound H
  rw [show W 1-W (-1)=8/5 by unfold W;ring] at q
  exact q.trans_lt (by linarith)

theorem dominates (A S H M : ℝ) (hp : H>0) (mp : M>0) :
    2*A*S*H ≥ 3*M^2*H^2 ↔ H ≤ 2*A*S/(3*M^2) := by
  rw [le_div_iff₀ (show 0 < 3*M^2 by nlinarith [sq_pos_of_pos mp])]
  rw [← mul_le_mul_iff_of_pos_right hp]
  constructor <;> intro z <;> linarith

theorem delay (A S C H t V : ℝ) (h : 2*t*H=1) (g : V*t=C*A*S) :
    V=2*C*A*S*H := by linear_combination 2*H*g - V*h

theorem tree (x y : ℝ) (h : x=0) (g : y=0) : x^2-y^2=0 := by rw [h,g];ring

theorem ratio (k b x y : ℝ) :
    (k*x^2)*(b*y)^2=(k*y^2)*(b*x)^2 := by ring

#print axioms ratio
#print axioms productError
#print axioms unitProd
#print axioms four
#print axioms cell
#print axioms bound
#print axioms integral
#print axioms dominates
#print axioms delay
#print axioms tree
end Tension
