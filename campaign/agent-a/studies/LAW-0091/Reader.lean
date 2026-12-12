import Std
namespace Reader
-- R and C interchangeable under an unbiased product preparation.
def record (b source f d : Bool) := (f ^^ b, d ^^ (b && source))
def tag (b r _c f d : Bool) := record b r f d
def decoy (b _r c f d : Bool) := record b c f d
theorem relabel (b r c f d : Bool) : tag b r c f d = decoy b c r f d := rfl
theorem involution (b z f d : Bool) :
    let y := record b z f d
    record b z y.1 y.2 = (f,d) := by
  revert b z f d
  decide
theorem different (d : Bool) :
    (record true true false d).2 ≠ (record true false false d).2 := by
  cases d <;> decide
theorem sameWhenBlank (z f d : Bool) : record false z f d = (f,d) := by
  revert z f d; decide
-- Sum of any integer-valued observable over all fair branch and coin pairs.
def total (h : Bool → Bool → Int) := h false false + h false true + h true false + h true true
theorem fair (h : Bool → Bool → Int) : total h = total (fun x y => h y x) := by
  simp only [total]
  omega
theorem sameRegisters (b f d : Bool) (score : Bool × Bool → Int) :
    total (fun r c => score (tag b r c f d)) =
    total (fun r c => score (decoy b r c f d)) := by
  exact (fair (fun r c => score (decoy b r c f d))).symm
theorem swapWork (P Q gap : Int) :
    P*gap - Q*gap = (P-Q)*gap := by rw [Int.sub_mul]
theorem swapAgain {α : Type} (x : α × α) : x.swap.swap=x := by rfl
theorem inverseRead (r d : Bool) : ((d ^^ r) ^^ r) = d := by cases r <;> cases d <;> decide
theorem rawVsErase (x : Int) : x+(-x)=0 ∧ x-(-x)=2*x := by omega
theorem jointBlank : 15*1+1*15 = (30:Nat) ∧ (15:Nat)*16+16=256 := by decide
-- Isolated calibration in eighths, λ=1, 4g²=144, u=1,12,144.
def num (u : Nat) := 144*u
def den (u : Nat) := (1+u)*(144+u)
theorem equalPilot : num 1 * den 144 = num 144 * den 1 := by decide
theorem beats (u : Nat) (h : u=1 ∨ u=144) :
    num 12 * den u > num u * den 12 := by
  rcases h with h|h <;> subst u <;> decide
theorem referenceBreak : (144-1:Nat)*1 ≠ (1-1)*144 := by decide
-- Lower and upper numerical enclosures supplied externally in millionths.
theorem cannotFit (x a b : Int) (ha : a ≤ 174044) (hb : 194667 ≤ b)
    (h : x-a ≤ 10000) : b-x > 10000 := by omega
theorem support (p : Int) : p+(-p)=0 := by omega
theorem partition (s f d l r : Int) (h : s+f+d+l+r=24) (k w : Int)
    (e : k=w) : s+f+d+l+r+k=24+w := by omega
-- Uniform prior over histories. Entries below are sums of correct
-- probability mass per output symbol, scaled to common denominator D.
theorem capacity (D : Nat) (bins : List Nat) (h : ∀ v ∈ bins, v ≤ D) :
    bins.sum ≤ bins.length * D := by
  induction bins with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have hs := ih (by intro y hy; exact h y (List.mem_cons_of_mem x hy))
    simp only [List.sum_cons,List.length_cons,Nat.succ_mul]
    omega
theorem required (bins : List Nat) (D n ok : Nat) (h : ∀ v ∈ bins, v ≤ D)
    (quality : n*ok ≤ bins.sum) : n*ok ≤ bins.length*D :=
  Nat.le_trans quality (capacity D bins h)
theorem threeBits (bins : List Nat) (h : ∀ v ∈ bins, v ≤ 100)
    (quality : 8*99 ≤ bins.sum) : 8 ≤ bins.length := by
  have u := required bins 100 8 99 h quality
  omega
end Reader
namespace Reader
-- A real antisymmetric nearest-neighbor matrix reverses under alternating rephasing.
def paritySign (i : Nat) : Int := if i%2=0 then 1 else -1
theorem alternate (i : Nat) : paritySign (i+1) = -paritySign i := by
  unfold paritySign
  split <;> split <;> omega
theorem sameEnergy (i : Nat) (a : Int) :
    (paritySign i * a)*(paritySign i * a)=a*a := by
  unfold paritySign
  split <;> simp only [Int.one_mul,Int.neg_mul,Int.mul_neg,Int.neg_neg]
theorem endFlip (n : Nat) (h : n%2=0) (positive : n>0) :
    paritySign (n-1) = -1 := by
  unfold paritySign
  split <;> omega
theorem recurrenceSign (x y : Int) (h : x=y) : x*x = (-y)*(-y) := by
  rw [h,Int.neg_mul,Int.mul_neg,Int.neg_neg]
theorem noPhaseFromProfile {α : Type} (read : α → Int) (a b : α) (same : a=b)
    (plus : 100-read a ≤ 1) : read b - (-100) > 1 := by
  rw [same] at plus
  omega
theorem endVisibility : 2*(7:Nat)^7 < 8^7 := by decide
end Reader
