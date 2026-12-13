import Std
namespace Carrier
-- Pascal recursion in Nat. No truncating division occurs.
def bin : Nat → Nat → Nat
  | 0,0 => 1
  | 0,_+1 => 0
  | _+1,0 => 1
  | m+1,n+1 => bin m n + bin m (n+1)

theorem unmarked (m n : Nat) :
   (n+1) * bin m (n+1) + n * bin m n = m * bin m n := by
  induction m generalizing n with
  | zero => cases n <;> simp [bin]
  | succ m ih =>
    cases n with
    | zero =>
      have h:=ih 0
      have h0 : bin m 0 = 1 := by cases m <;> rfl
      simp only [Nat.zero_add,Nat.one_mul,Nat.zero_mul,Nat.add_zero,h0,Nat.mul_one] at h
      simp [bin,h,h0]
      <;> omega
    | succ n =>
      have a:=ih n
      have b:=ih (n+1)
      rw [bin,bin]
      simp only [Nat.mul_add,Nat.add_mul,Nat.one_mul] at a b ⊢
      omega

theorem tagged (m n : Nat) :
    (n+1) * bin (m+1) (n+1) = (m+1)*bin m n := by
  rw [bin]
  have k:=unmarked m n
  simp only [Nat.mul_add,Nat.add_mul,Nat.one_mul] at k ⊢
  omega

theorem block (n : Nat) (F : Nat → Int) :
    F (0+(n+1))=F (1+n) := by congr 1; omega

theorem shift (m n d : Int) : (m+n)*d-m*d=n*d := by
  rw [Int.add_mul]; omega

theorem lossDet (m n : Int) : (2*m-n)*n-m*n=(m-n)*n := by
  simp only [Int.sub_mul,Int.mul_assoc]
  omega

theorem positive (m n : Int) (a : 0 ≤ n) (b : n ≤ m) :
    m*n ≤ (2*m-n)*n := Int.mul_le_mul_of_nonneg_right (by omega) a

theorem earlyLate (base delta target : Int) (lo : base ≤ target) :
    base+delta ≤ target ∨ base-delta ≤ target := by omega

theorem opposed (base p q target : Int) (trace: p+q=2*base) (lo: base ≤ target) :
    p ≤ target ∨ q ≤ target := by omega

theorem imaginaryCancel (a b x y : Int) :
    (a*x+b*y)+(a*(-x)+b*(-y))=0 := by
  simp only [Int.mul_neg]; omega

theorem delayAmbiguity (a b hold eps : Int) (gap : 2*eps < b-a) :
    eps < hold-a ∨ eps < b-hold := by omega

theorem swapRadar (a b : Int) : a+b=b+a := Int.add_comm _ _

theorem eventBudget (deadline opening earliest latest : Int)
    (before : latest+deadline<earliest+opening) :
    deadline+(latest-earliest)<opening := by omega

theorem clickLedger (pos neg miss total : Int) (p : pos+neg+miss=total) :
    pos-neg+miss=total-2*neg := by omega

theorem matchRates (g : Int) :
    2*g*(1+4+9+16)=15*4*g := by
  omega

theorem chainSpacing (L d : Int) :
    (L+1)*d-L*d=d := by rw [Int.add_mul,Int.one_mul]; omega
#print axioms unmarked
#print axioms tagged
#print axioms block
#print axioms shift
#print axioms lossDet
#print axioms positive
#print axioms earlyLate
#print axioms opposed
#print axioms imaginaryCancel
#print axioms delayAmbiguity
#print axioms swapRadar
#print axioms eventBudget
#print axioms clickLedger
#print axioms matchRates
#print axioms chainSpacing
end Carrier
