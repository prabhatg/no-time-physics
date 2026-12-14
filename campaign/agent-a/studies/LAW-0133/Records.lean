import Std
namespace Records

def tally : List Bool → Int
  | [] => 0
  | h :: hs => (if h then 1 else 0) + tally hs
def charge : List Bool → Int
  | [] => 0
  | h :: hs => (if h then 31 else 25) + charge hs
def paid : Int → List Bool → Prop
  | w, [] => w ≥ 0
  | w, h::hs => w ≥ (if h then 31 else 25) ∧ paid (w - (if h then 31 else 25)) hs

theorem nonneg (a : List Bool) : 0 ≤ charge a := by
  induction a with
  | nil => decide
  | cons h t ih => cases h <;> simp [charge] <;> omega

theorem allPrefixes (w : Int) (a : List Bool) : paid w a ↔ w ≥ charge a := by
  induction a generalizing w with
  | nil => simp [paid,charge]
  | cons h t ih =>
    have hn := nonneg t
    simp only [paid,charge,ih]
    omega

theorem total (a : List Bool) : charge a = 25*(a.length : Int)+6*tally a := by
  induction a with
  | nil => simp [tally,charge]
  | cons h t ih => cases h <;> simp [tally,charge] <;> omega

theorem budget (a : List Bool) (n : a.length = 64) : paid 1856 a ↔ tally a ≤ 42 := by
  rw [allPrefixes,total,n]
  omega

theorem exhaust (a : List Bool) (w : Int) (h : paid w a) :
    25*(a.length : Int) ≤ w := by
  rw [allPrefixes] at h
  suffices 25*(a.length : Int) ≤ charge a by omega
  clear h
  induction a with
  | nil => simp [charge]
  | cons h t ih => cases h <;> simp [charge] <;> omega

theorem memoryRoundTrip (m h : Bool) : ((m ^^ (!h)) ^^ (!h)) = m := by
  cases m <;> cases h <;> decide

theorem constantErase {A : Type} (a b : A) (f : Bool × A → Bool × A)
    (inj : ∀ ⦃x y⦄, f x = f y → x = y)
    (p : f (false,a) = (false,b)) (q : f (true,a) = (false,b)) : False := by
  have h := inj (p.trans q.symm)
  cases h

theorem noTrap {A : Type} (f : A → A) (inj : ∀ ⦃x y⦄, f x = f y → x = y)
    (a b : A) (p : f a = b) (q : f b = b) : a = b := inj (p.trans q.symm)

theorem pairs (ll lh hl hh k : Int) (empty : ll = 0)
    (stationary : lh = hl) (low : ll + lh = 3*k)
    (high : hl + hh = 5*k) :
    lh + hl = 6*k ∧ hh = 2*k := by omega

def resid : List Int → Int
  | [] => 0
  | h::t => 8*h - 5 + resid t

theorem cycleSum (a : List Int) : resid a = 8*a.sum - 5*(a.length : Int) := by
  induction a with
  | nil => simp [resid]
  | cons h t ih => simp [resid]; omega

theorem cycleObstruction (a : List Int) (h : a.length % 8 ≠ 0) :
    resid a ≤ -1 ∨ 1 ≤ resid a := by
  have k := cycleSum a
  omega

theorem boundedDiscrepancy (a : List Int) (h : resid a = 0) :
    a.length % 8 = 0 := by
  have k := cycleSum a
  omega

theorem gapVariance (u : Int) (h : 0 ≤ u) (k : u ≤ 7) : u*(8-u) ≤ 16 := by
  have cases : u = 0 ∨ u = 1 ∨ u = 2 ∨ u = 3 ∨ u = 4 ∨ u = 5 ∨ u = 6 ∨ u = 7 := by omega
  rcases cases with h|h|h|h|h|h|h|h <;> subst u <;> decide

#print axioms nonneg
#print axioms allPrefixes
#print axioms total
#print axioms budget
#print axioms exhaust
#print axioms memoryRoundTrip
#print axioms constantErase
#print axioms noTrap
#print axioms pairs
#print axioms cycleSum
#print axioms cycleObstruction
#print axioms boundedDiscrepancy
#print axioms gapVariance
end Records
