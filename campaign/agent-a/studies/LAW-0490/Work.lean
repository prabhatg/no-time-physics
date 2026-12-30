import Mathlib

namespace L490
variable (a b c d x y z w : ℝ)

theorem labelGauge (h : a+b ≠ 0) (k : c ≠ 0) :
    (c*a)/(c*a+c*b) = a/(a+b) := by
  rw [← mul_add]
  field_simp

theorem labelsDetermineRatio (u : a+b ≠ 0) (v : c+d ≠ 0) :
    a/(a+b) = c/(c+d) ↔ a*d = c*b := by
  rw [div_eq_div_iff u v]
  constructor <;> intro p <;> nlinarith

theorem raceGap (h : (1-w)*a+w*b ≠ 0) :
    w*a+(1-w)*b-a*b/((1-w)*a+w*b) =
      w*(1-w)*(a-b)^2/((1-w)*a+w*b) := by
  field_simp <;> ring

theorem reversible (h : x ≠ 0) (p : x*a=x*b) : a=b :=
  mul_left_cancel₀ h p

theorem transfer {V : Type} {E : V → V → Prop} (r : V → ℝ)
    (p : ∀ i j, E i j → r i = r j) {i j : V}
    (h : Relation.ReflTransGen E i j) : r i = r j := by
  induction h with
  | refl => rfl
  | tail _ e ih => exact ih.trans (p _ _ e)

theorem finiteBounds (h : 1 ≤ a) (p : 0 ≤ x) :
    1/a ≤ (1+x)/(a+x) ∧ (1+x)/(a+x) ≤ 1 := by
  have u : 0 < a := by linarith
  constructor
  · rw [div_le_div_iff₀ u (by positivity)]
    nlinarith
  · rw [div_le_iff₀ (by positivity)]
    linarith

theorem localGate (p : 0 ≤ x) : (1+x)/(1+x) = 1 := by
  apply div_self
  positivity

theorem eliminateGate (p : x+a ≠ 0) (q : x+b ≠ 0) (h : c ≠ 0) :
    (c/(x+b))/(c/(x+a)) = (x+a)/(x+b) := by
  field_simp

theorem inverseOdds (h : d ≠ 0) (p : x+a ≠ 0) (q : x+b ≠ 0) (r : x+c ≠ 0) :
    (1/(d/(x+c)) - 1/(d/(x+a)))*(b-a) =
    (1/(d/(x+b)) - 1/(d/(x+a)))*(c-a) := by
  field_simp <;> ring

theorem estimator (h : y ≠ 1) (p : x+a=y*(x+b)) :
    x=(y*b-a)/(1-y) := by
  rw [eq_div_iff (by linarith : 1-y ≠ 0)]
  nlinarith

theorem commonLoss (h : a+b+c ≠ 0) (p : b ≠ 0) :
    (a/(a+b+c))/(b/(a+b+c))=a/b := by
  field_simp

theorem biasCopy (h : a ≠ 0) : (b*a)/a=b := by
  field_simp

theorem distanceDelay :
    a*(x+c)-a*(y+c)=a*(x-y) := by ring

theorem logCross :
    (a*(x+c)-a*(y+c))*(b*(z+d)-b*(w+d)) =
    (b*(x+d)-b*(y+d))*(a*(z+c)-a*(w+c)) := by ring

theorem pathGauge (h : c ≠ 0) : (a/c)*(c*x)=a*x := by
  field_simp

theorem numberOfPairs (h : x ≠ 0) :
    (a*x)*(b*x)/x = a*b*x := by
  field_simp <;> ring

end L490
#print axioms L490.labelGauge
#print axioms L490.labelsDetermineRatio
#print axioms L490.raceGap
#print axioms L490.reversible
#print axioms L490.transfer
#print axioms L490.finiteBounds
#print axioms L490.localGate
#print axioms L490.eliminateGate
#print axioms L490.inverseOdds
#print axioms L490.estimator
#print axioms L490.commonLoss
#print axioms L490.biasCopy
#print axioms L490.distanceDelay
#print axioms L490.logCross
#print axioms L490.pathGauge
#print axioms L490.numberOfPairs
