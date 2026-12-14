import Std
namespace Tags
def parity : List Int → Int
  | [] => 1
  | x::xs => x*parity xs

-- Hidden bit summed out in every proper marginal.
theorem concat (xs ys : List Int) :
    parity (xs++ys)=parity xs * parity ys := by
  induction xs with
  | nil => simp [parity]
  | cons x xs ih => simp only [List.cons_append,parity,ih,Int.mul_assoc]

theorem hidden (xs ys : List Int) (u : Int) :
    parity (xs++u::ys) = -parity (xs++(-u)::ys) := by
  simp only [concat,parity,Int.neg_mul,Int.mul_neg,Int.neg_neg]

theorem marginal (xs ys : List Int) (a b r : Int) :
    (a+r*parity (xs++1::ys))+(b+r*parity (xs++(-1)::ys))=a+b := by
  rw [hidden xs ys 1,Int.mul_neg];omega

theorem square (xs : List Int) (h : ∀ x ∈ xs, x*x=1) :
    parity xs * parity xs=1 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [parity,Int.mul_assoc,←Int.mul_assoc (parity xs) x,Int.mul_comm (parity xs) x,
      Int.mul_assoc x (parity xs),ih (by intro y hy;exact h y (by simp [hy])),
      Int.mul_one,h x (by simp)]

theorem contrast (xs : List Int) (h : ∀ x ∈ xs, x*x=1) (p r : Int) :
    (p+r*parity xs)*parity xs=p*parity xs+r := by
  rw [Int.add_mul,Int.mul_assoc,square xs h,Int.mul_one]

-- Unnormalized binary transition weights s + x*y*r.
def moment (s r : Int) : Nat → Int → Int
  | 0,_ => 1
  | n+1,x => (s+x*r)*moment s r n 1 - (s-x*r)*moment s r n (-1)

theorem two (s r : Int) (n : Nat) (y : Int) (h : ∀ x, moment s r n x=y)
    (x : Int) : moment s r (n+2) x=(4*(s*r))*y := by
  simp only [moment,h,Int.one_mul,Int.neg_mul,Int.sub_neg,Int.add_mul,Int.sub_mul,
    Int.mul_add,Int.mul_sub,Int.mul_neg,Int.mul_assoc]
  omega

theorem even (s r : Int) (n : Nat) (x : Int) :
    moment s r (2*n) x=(4*(s*r))^n := by
  induction n generalizing x with
  | zero => simp [moment]
  | succ n ih => rw [Nat.mul_succ,two s r _ _ ih,Int.pow_succ,Int.mul_comm]

theorem odd (s r : Int) (n : Nat) :
    moment s r (2*n+1) 1+moment s r (2*n+1) (-1)=0 := by
  simp only [moment,even,Int.one_mul,Int.neg_mul,Int.sub_neg,Int.add_mul,Int.sub_mul]
  omega

theorem error (v p q : Int) : v*p-v*q=v*(p-q) := by rw [Int.mul_sub]
theorem rivalScore (tot good bad : Int)
    (h : good+bad=tot) : 2*good≤tot ∨ 2*bad≤tot := by omega
theorem visibility (success same diff signal : Int)
    (a : same+diff=success) (b : same-diff=signal) :
    2*same=success+signal := by omega
end Tags
#print axioms Tags.concat
#print axioms Tags.hidden
#print axioms Tags.marginal
#print axioms Tags.square
#print axioms Tags.contrast
#print axioms Tags.two
#print axioms Tags.even
#print axioms Tags.odd
#print axioms Tags.error
#print axioms Tags.rivalScore
#print axioms Tags.visibility

namespace Tags
-- Pointwise sharp lower bound. Sum over all words with nonnegative
-- weights to pass from the number of defective bonds to its expectation.
theorem unionBound (xs : List Int) (h : ∀ x ∈ xs, x=1 ∨ x= -1) :
    parity xs ≤ 1 ∧ 1-parity xs ≤ (xs.map (fun x => 1-x)).sum ∧
    -1 ≤ parity xs := by
  induction xs with
  | nil => simp [parity]
  | cons x xs ih =>
    have a := ih (by intro z hz; exact h z (by simp [hz]))
    rcases h x (by simp) with e|e <;>
      simp only [e,parity,Int.neg_mul,Int.one_mul,List.map_cons,List.sum_cons] <;> omega

theorem averageBound (xs : List (Int × Int)) (h : ∀ p ∈ xs, p.1≤p.2) :
    (xs.map Prod.fst).sum ≤ (xs.map Prod.snd).sum := by
  induction xs with
  | nil => exact Int.le_refl _
  | cons x xs ih =>
    have a := ih (by intro p hp; exact h p (by simp [hp]))
    have b := h x (by simp)
    simp only [List.map_cons,List.sum_cons]; omega
end Tags
#print axioms Tags.unionBound
#print axioms Tags.averageBound
