import Std

/- In a DVR a uniquely least valuation cannot cancel. The error ideals are
   (tH,t²) and (tS,tH,t²). The hypotheses below express the resulting
   necessary valuation inequalities when ord H < ord t. Infinite ord S
   is already impossible because H² would lead alone. -/
theorem noEarlyH (m h s : Nat)
    (lead : h < m)
    (first : 2*h = m+s)
    (second : m+s ≤ h+s ∨ m+h ≤ h+s ∨ 2*m ≤ h+s) : False := by
  omega

theorem orderAtLeastT (m h s : Nat)
    (first : h < m → 2*h = m+s)
    (second : m+s ≤ h+s ∨ m+h ≤ h+s ∨ 2*m ≤ h+s)
    (next : m+s ≥ 2*h ∨ m+s ≥ m+h ∨ m+s ≥ 2*m) :
    m ≤ h ∧ m ≤ s := by
  have hm : m ≤ h := by
    apply Nat.le_of_not_lt
    intro lt
    exact noEarlyH m h s lt (first lt) second
  omega

#print axioms noEarlyH
#print axioms orderAtLeastT
