import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Set
namespace Barrier
-- Backward e-fold derivative at any regular point. H denotes h squared.
theorem localBound (X Y H r F dX dY dH : ℝ)
    (hx : 0<X) (hy : 0<Y) (hh : 1<H) (hr : 0≤r) (hf : 0≤F)
    (hc : H=X+r+Y) (a : dH=4*H-Y)
    (b : H*(dY-Y)=X+Y-Y^2/4)
    (c : dX=4*X+3*Y+F-dY) :
    3*Y/4 < dY ∧ 3*X+Y < dX ∧ 3*H < dH := by
  have h : Y < H := by linarith
  have lo : 3*Y/4 < dY := by
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_left hn (show 0 ≤ H by linarith),
      mul_lt_mul_of_pos_left h hy]
  have hi : dY < X+2*Y := by
    by_contra! hn
    nlinarith [mul_le_mul_of_nonneg_left hn (show 0 ≤ H by linarith),
      mul_pos (sub_pos.mpr hh) (add_pos hx hy), sq_nonneg Y]
  exact ⟨lo,by linarith,by linarith⟩

-- First-exit argument with derivatives only in the open interval.
theorem persist (X Y H : ℝ → ℝ) (T : ℝ) (ht : 0≤T)
    (cx : Continuous X) (cy : Continuous Y) (ch : Continuous H)
    (x0 : 0<X 0) (y0 : 0<Y 0) (h0 : 1<H 0)
    (hp : ∀ t ∈ Ioo 0 T, 0<X t → 0<Y t → 1<H t →
      0<deriv X t ∧ 0<deriv Y t ∧ 0<deriv H t) :
    0<X T ∧ 0<Y T ∧ 1<H T := by
  let bad := {t | X t ≤ 0} ∪ ({t | Y t ≤ 0} ∪ {t | H t ≤ 1})
  have hb : IsClosed bad := (isClosed_le cx continuous_const).union
    ((isClosed_le cy continuous_const).union (isClosed_le ch continuous_const))
  by_contra! hn
  have endBad : T ∈ bad := by
    change X T ≤ 0 ∨ Y T ≤ 0 ∨ H T ≤ 1
    by_cases hx : 0<X T
    · by_cases hy : 0<Y T
      · exact Or.inr (Or.inr (hn hx hy))
      · exact Or.inr (Or.inl (not_lt.mp hy))
    · exact Or.inl (not_lt.mp hx)
  obtain ⟨b,bb,first⟩ := (isCompact_Icc.inter_right hb).exists_isLeast
    (show (Icc 0 T ∩ bad).Nonempty from ⟨T,⟨ht,le_rfl⟩,endBad⟩)
  have hb0 : 0 ≤ b := bb.1.1
  have hbt : b ≤ T := bb.1.2
  have hd : ∀ t ∈ interior (Icc 0 b), 0<deriv X t ∧ 0<deriv Y t ∧ 0<deriv H t := by
    rw [interior_Icc]
    intro t ht'
    have good : t ∉ bad := fun q =>
      (not_le.mpr ht'.2) (first ⟨⟨ht'.1.le,(ht'.2.le.trans hbt)⟩,q⟩)
    apply hp t ⟨ht'.1,ht'.2.trans_le hbt⟩
    · exact lt_of_not_ge (fun h => good (Or.inl h))
    · exact lt_of_not_ge (fun h => good (Or.inr (Or.inl h)))
    · exact lt_of_not_ge (fun h => good (Or.inr (Or.inr h)))
  have keep (g : ℝ → ℝ) (cg : Continuous g)
      (pg : ∀ t ∈ interior (Icc 0 b), 0<deriv g t) : g 0 ≤ g b :=
    (strictMonoOn_of_deriv_pos (convex_Icc 0 b) cg.continuousOn pg).monotoneOn
      ⟨le_rfl,hb0⟩ ⟨hb0,le_rfl⟩ hb0
  rcases bb.2 with q | q | q
  · exact (not_le.mpr (x0.trans_le (keep X cx fun i hi => (hd i hi).1))) q
  · exact (not_le.mpr (y0.trans_le (keep Y cy fun i hi => (hd i hi).2.1))) q
  · exact (not_le.mpr (h0.trans_le (keep H ch fun i hi => (hd i hi).2.2))) q

theorem noRest (h V dY : ℝ) (hh : 0<h) (hd : 0<dY) (hv : V= -h*dY) : V<0 := by
  nlinarith [mul_pos hh hd]

theorem momentum (H Y r V h : ℝ) (hH : H=h^2)
    (hc : (1+Y)*H+h*V=r+Y^2/4) :
    h*(-V-h*Y)=H-r-Y+Y-Y^2/4 := by rw [hH] at *; nlinarith

theorem split (h s z : ℝ) (hs : h=s+z/2) : h^2-s^2=z*(s+z/4) := by
  rw [hs]
  ring

theorem logarithmic (a b c d x y : ℝ) :
    ((a-d)^2+(b+c)^2)*(x^2+y^2)^2 -
    ((a-d)*(x^2-y^2)+2*(b+c)*x*y)^2 =
    ((b+c)*(x^2-y^2)-2*(a-d)*x*y)^2 := by ring

theorem chargeRate (G q i F Y : ℝ) :
    (5-q/2)*G+F-Y-i*G = (5-q/2-i)*(G-Y)+(4-q/2-i)*Y+F := by ring

theorem chargeBound (D q i F Y : ℝ) (hd : 0 ≤ D) (hy : 0<Y)
    (hq : q ≤ 1) (hi : i ≤ 1) :
    7/2*D+F < (5-q/2-i)*D+(4-q/2-i)*Y+F := by
  have a := mul_nonneg (show 0≤ 5-q/2-i-7/2 by linarith) hd
  have b := mul_pos (show 0< 4-q/2-i by linarith) hy
  linarith

theorem inward (i r : ℝ) (hi : i < 1) (hr : 0 ≤ r) :
    i-r*i^2-3+3/4 < 0 := by nlinarith [mul_nonneg hr (sq_nonneg i)]

theorem pulse (t : ℝ) :
    1-3*t^2+3*t^4-t^6=(1-t^2)^3 := by ring

#print axioms localBound
#print axioms persist
#print axioms noRest
#print axioms momentum
#print axioms split
#print axioms logarithmic
#print axioms chargeRate
#print axioms chargeBound
#print axioms inward
#print axioms pulse
end Barrier
