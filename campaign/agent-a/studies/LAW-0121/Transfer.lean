import Std
namespace Transfer
-- Differences of neighboring hitting probabilities obey a geometric recurrence.
-- u and v are integer-scaled up/down weights, f is a cleared potential.
def diff (f : Nat → Int) (n : Nat) := f (n+1)-f n

theorem localLaw (f : Nat → Int) (u v h : Int) (n : Nat)
    (e : (u+v+h)*f (n+1) = u*f (n+2)+v*f n+h*f (n+1)) :
    u*diff f (n+1) = v*diff f n := by
  unfold diff
  rw [show n+1+1=n+2 by omega]
  simp only [Int.add_mul, Int.mul_sub] at *
  omega

theorem geometric (f : Nat → Int) (u v : Int) (L : Nat)
    (h : ∀ n, n<L → u*diff f (n+1)=v*diff f n)
    (n : Nat) (k : n≤L) :
    u^n*diff f n=v^n*diff f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Int.pow_succ,Int.mul_assoc,h n (by omega),Int.mul_left_comm,
      ih (by omega),Int.pow_succ,Int.mul_assoc,Int.mul_left_comm v]

-- Finite-horizon recurrence for signed or unsigned exit weights.
def walk (u v h : Int) (L : Nat) : Nat → Nat → Int
  | 0,j => if j=L then 1 else 0
  | n+1,j =>
    if j=0 then 0 else if j=L then (u+v+h)^(n+1)
    else u*walk u v h L n (j+1)+v*walk u v h L n (j-1)+h*walk u v h L n j

theorem cannotArrive (u v h : Int) (L n j : Nat) (short : j+n<L) :
    walk u v h L n j=0 := by
  induction n generalizing j with
  | zero => simp [walk,show j≠L by omega]
  | succ n ih =>
    rw [walk]
    split
    · rfl
    · rw [if_neg (show j≠L by omega),ih (j+1) (by omega),
         ih (j-1) (by omega),ih j (by omega)]
      simp

theorem justEnough (u v h : Int) (L n j : Nat) (pos : 0<j) (e : j+n=L) :
    walk u v h L n j=u^n := by
  induction n generalizing j with
  | zero => simp [walk,show j=L by omega]
  | succ n ih =>
    rw [walk,if_neg (by omega),if_neg (by omega),ih (j+1) (by omega) (by omega),
        cannotArrive u v h L n (j-1) (by omega),cannotArrive u v h L n j (by omega)]
    simp [Int.pow_succ,Int.mul_comm]

-- If 2 f = x A and h-g = (1-x) A, the common-phase hold is fixed
-- by f and x = |chi|². All terms are scaled consistently.
theorem holdFormula (x y A f gap : Int)
    (a : 2*f=x*A) (b : gap=y*A) : x*gap=y*(2*f) := by
  rw [a,b,Int.mul_left_comm]

theorem identifiable (x y a b f : Int) (nz : x≠0)
    (h : x*a=y*f) (k : x*b=y*f) : a=b := by
  have z : x*(a-b)=0 := by rw [Int.mul_sub,h,k,Int.sub_self]
  rcases Int.mul_eq_zero.mp z with s|s <;> omega

-- Two directions in a thermal hold, opposite signs cost four momentum units squared.
theorem flips (q : Int) : (q-(-q))*(q-(-q))=4*(q*q) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_neg,Int.neg_mul,Int.neg_neg]
  omega

theorem balanced (u v n : Int) : u*n-v*n=(u-v)*n := by rw [Int.sub_mul]
theorem oddSwap (H K p q : Int) :
    (p*H+q*K)-(q*H+p*K)=(p-q)*(H-K) := by
  simp only [Int.sub_mul,Int.mul_sub]
  omega

theorem ambiguity {S : Type} (f : S → Bool) (x y : S) (same : x=y) (a : Bool) :
    ¬(f x=a ∧ f y=(!a)) := by
  subst y
  cases a <;> simp

theorem records (p a b c : Nat) (ledger : p=a+b+c) : a+b≤p := by omega
theorem noUncopy {S : Type} (f : S → S) (read : S → Bool) (x y : S)
    (dist : read x ≠ read y) (keep : ∀ z, read (f z)=read z) : f x≠f y := by
  intro h
  apply dist
  rw [←keep x,h,keep]

#print axioms localLaw
#print axioms geometric
#print axioms cannotArrive
#print axioms justEnough
#print axioms holdFormula
#print axioms identifiable
#print axioms flips
#print axioms balanced
#print axioms oddSwap
#print axioms ambiguity
#print axioms records
#print axioms noUncopy
end Transfer
