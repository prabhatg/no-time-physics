import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Single

theorem slope (s l : ℝ) : s*(2*l) = s*l + s*l := by ring
theorem dropped (s l : ℝ) (hs : s > 0) (hl : l > 0) :
    s*l < s*l+s*l := by linarith [mul_pos hs hl]
theorem mass (u l f : ℝ) : (u-2*l)*f+(2*l)*f = u*f := by ring
theorem fixedPole (c a : ℝ) (hc : c > 0) (ha : a = c) (hb : a = 2*c) : False := by linarith
theorem forcePrice (x a : ℝ) (h : 2*x^2=a^2) (ha : a^2 ≤ 23/10)
    (hx : 15/10 ≤ x) : False := by nlinarith
theorem alignment (d t : ℝ) (h : t+(t-d)=0) : 2*t=d := by linarith
theorem budget (w d e p : ℝ) (hw : -p ≤ w) (hd : p+e < d) : e < d+w := by linarith

noncomputable def extra (x y c : ℝ) := y^2*(x^2+y^2)/2+c*y^4
theorem axis (x c : ℝ) : extra x 0 c = 0 := by unfold extra;ring
theorem stable (x y c : ℝ) (hc : 0 ≤ c) : 0 ≤ extra x y c := by
  unfold extra
  positivity
theorem transverse (x y c : ℝ) :
    extra x y c+extra x (-y) c-2*extra x 0 c =
    y^2*(x^2+y^2*(1+2*c)) := by unfold extra;ring
theorem quartic (a c : ℝ) (h : 24*c = 4-a) : (-a-4+24*c)/2 = -a := by linarith
theorem sixth (a c : ℝ) (h : 24*c = 4-a) : 16-480*c = 20*a-64 := by linarith
theorem sixthGap (a c k : ℝ) (h : 24*c=4-a) (ha : a ≤ 1) (hk : -2 ≤ k) :
    16-480*c < k := by linarith
theorem mimic (a c k d : ℝ) (h : 24*c=4-a) (hd : 720*d=k+64-20*a) :
    16-480*c+720*d=k := by linarith
theorem harmGap (a u v : ℝ) (ha : a < 1) (hv : 0 ≤ v) (h : u+4*v=1) :
    a < u+16*v := by linarith
end Single
#print axioms Single.slope
#print axioms Single.dropped
#print axioms Single.mass
#print axioms Single.fixedPole
#print axioms Single.forcePrice
#print axioms Single.alignment
#print axioms Single.budget
#print axioms Single.axis
#print axioms Single.stable
#print axioms Single.transverse
#print axioms Single.quartic
#print axioms Single.sixth
#print axioms Single.sixthGap
#print axioms Single.mimic
#print axioms Single.harmGap

namespace Single
-- Pairs hold the value and radial derivative. Work modulo the square of
-- the radial increment, so jet multiplication implements the product rule.
noncomputable def times (x y : ℝ × ℝ) : ℝ × ℝ :=
  (x.1*y.1, x.2*y.1+x.1*y.2)

theorem firstProduct (x y : ℝ × ℝ) (s : ℝ) :
    (x.1+s*x.2)*(y.1+s*y.2) =
    (times x y).1+s*(times x y).2+s^2*x.2*y.2 := by
  unfold times
  dsimp
  ring

-- A and B are a row of the original Yukawa matrix, dots encoded by d.
-- Right multiplication by [[c,-s],[s,c]] with angular speed w.
noncomputable def fixedRow (a da b db s c w : ℝ) : (ℝ × ℝ) × (ℝ × ℝ) :=
  (times (a,da) (c,-s*w)+times (b,db) (s,c*w),
   times (a,da) (-s,-c*w)+times (b,db) (c,-s*w))

theorem fixedEntries (a da b db s c w : ℝ) :
    fixedRow a da b db s c w =
     ((a*c+b*s, da*c+db*s+w*(-a*s+b*c)),
      (-a*s+b*c, -da*s+db*c-w*(a*c+b*s))) := by
  unfold fixedRow times
  apply Prod.ext <;> apply Prod.ext <;> dsimp <;> ring

theorem fixedUndo (a da b db s c w : ℝ) (hn : s^2+c^2=1) :
    let P := fixedRow a da b db s c w
    (P.1.1*c-P.2.1*s, P.1.1*s+P.2.1*c)=(a,b) := by
  rw [fixedEntries]
  apply Prod.ext <;> dsimp
  · linear_combination a*hn
  · linear_combination b*hn

theorem derivativeUndo (a da b db s c w : ℝ) (hn : s^2+c^2=1) :
    let P := fixedRow a da b db s c w
    (P.1.2*c-P.2.2*s, P.1.2*s+P.2.2*c)=(da+w*b,db-w*a) := by
  rw [fixedEntries]
  apply Prod.ext <;> dsimp
  · linear_combination (da+w*b)*hn
  · linear_combination (db-w*a)*hn

theorem carrierMismatch (Q dQ s c w : ℝ) (hn : s^2+c^2=1) :
    let P := fixedRow 0 0 Q dQ s c w
    P.1.2*c-P.2.2*s=w*Q := by
  have h := congrArg Prod.fst (derivativeUndo 0 0 Q dQ s c w hn)
  simpa using h

theorem carrierStrength (Q f w h : ℝ) (hf : f ≠ 0) (hw : w*f=h) :
    w*Q=h*Q/f := by
  apply (eq_div_iff hf).2
  linear_combination Q*hw

theorem extractMismatch (Q dQ s c w : ℝ) (hn : s^2+c^2=1) :
    let P := fixedRow 0 0 Q dQ s c w
    P.1.2*P.2.1-P.2.2*P.1.1=w*Q^2 := by
  rw [fixedEntries]
  dsimp
  linear_combination (w*Q^2)*hn
end Single
#print axioms Single.firstProduct
#print axioms Single.fixedEntries
#print axioms Single.fixedUndo
#print axioms Single.derivativeUndo
#print axioms Single.carrierMismatch
#print axioms Single.carrierStrength
#print axioms Single.extractMismatch
