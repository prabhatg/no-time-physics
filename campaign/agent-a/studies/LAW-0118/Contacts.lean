import Std
namespace Contacts

-- No scheduling variable is passed to a policy. next action depends only on the transcript.
inductive Act (Q D : Type) where
  | ask : Q → Act Q D
  | stop : D → Act Q D

variable {Q R D : Type}
abbrev Record (Q R : Type) := List (Q × R)
def play (p : Record Q R → Act Q D) (sense : Record Q R → Q → R)
    (h : Record Q R) : Nat → Option D
  | 0 => none
  | n+1 => match p h with
    | .stop d => some d
    | .ask a => play p sense ((a,sense h a)::h) n

theorem sameFuture (p : Record Q R → Act Q D) (s t : Record Q R → Q → R)
    (same : ∀ h a, s h a = t h a) (h : Record Q R) (n : Nat) :
    play p s h n = play p t h n := by
  induction n generalizing h with
  | zero => rfl
  | succ n ih =>
    simp only [play]
    cases p h with
    | stop => rfl
    | ask a =>
      simp only [same]
      exact ih _

theorem obstruction (p : Record Q R → Act Q Bool) (s t : Record Q R → Q → R)
    (same : ∀ h a, s h a = t h a) (n : Nat) :
    ¬ (play p s [] n = some true ∧ play p t [] n = some false) := by
  rw [sameFuture p s t same [] n]
  rintro ⟨a,b⟩
  rw [a] at b
  contradiction

-- Reordering independent book entries in a commutative integer ledger.
theorem ledger (a x y : Int) : (a+x)+y=(a+y)+x := by omega

-- Bounds and forecasts represented by scaled integers after common denominators.
def encloses (l h x : Int) := l ≤ x ∧ x ≤ h
theorem guardRight (l r u v x y m : Int)
    (a : encloses l r x) (b : encloses u v y) (g : m < l-v) : m < x-y := by
  unfold encloses at *
  omega
theorem guardLeft (l r u v x y m : Int)
    (a : encloses l r x) (b : encloses u v y) (g : r-u < -m) : x-y < -m := by
  unfold encloses at *
  omega
theorem neutral (l h x : Int) (a : encloses l h x) (z : x=0) : l ≤ 0 ∧ 0 ≤ h := by
  subst x
  exact a

theorem sensor (x e c : Int) (lo : -200 ≤ e) (hi : e ≤ 200)
    (a : 1000*c ≤ x+e) (b : x+e < 1000*(c+1)) :
    1000*c-200 ≤ x ∧ x < 1000*c+1200 := by omega

theorem twoTotals (a b c d x y : Int) (different : x ≠ y)
    (u : a+x*b=c+x*d) (v : a+y*b=c+y*d) : a=c ∧ b=d := by
  have f : (x-y)*(b-d)=0 := by
    rw [Int.sub_mul,Int.mul_sub,Int.mul_sub]
    omega
  rcases Int.mul_eq_zero.mp f with g|g
  · omega
  · have eq : b=d := by omega
    subst b
    exact ⟨by omega,rfl⟩

theorem probe (u v y e : Int) (h : (u+2*e)*y=e*v) :
    (u+2*e)*(v-2*y)=u*v := by
  rw [Int.mul_sub,Int.mul_left_comm (u+2*e) 2 y,h,Int.add_mul,Int.mul_assoc]
  omega

theorem telescope (v : List Int) (a : Int) :
    a-2*v.sum = v.foldl (fun b y => b-2*y) a := by
  induction v generalizing a with
  | nil => simp
  | cons x xs ih =>
    simp only [List.foldl_cons,List.sum_cons,← ih]
    omega

-- At a terminal release U=J*V and the daughter has the same ratio J.
theorem nullRatio (U V F B J : Int) (a : U=J*V) (b : U-2*F=J*(V-2*B)) :
    F=J*B := by
  rw [Int.mul_sub,Int.mul_left_comm J 2 B] at b
  omega

theorem split (v b j : Int) :
    j*(v-2*b) - (v-2*b) = (j-1)*(v-2*b) := by
  rw [Int.sub_mul,Int.one_mul]

theorem jump (r j : Int) : r*(1+j)-j*(1+r)=r-j := by
  rw [Int.mul_add,Int.mul_add,Int.mul_comm j r,Int.mul_one,Int.mul_one]
  omega

theorem boost (p m : Int) :
    (m+p)*(m-p)=m*m-p*p := by
  rw [Int.add_mul,Int.mul_sub,Int.mul_sub,Int.mul_comm p m]
  omega

theorem charge (n : Nat) (h : n ≤ 12) : 5*n + 9 ≤ 69 := by omega

#print axioms sameFuture
#print axioms obstruction
#print axioms ledger
#print axioms guardRight
#print axioms guardLeft
#print axioms neutral
#print axioms sensor
#print axioms twoTotals
#print axioms probe
#print axioms telescope
#print axioms nullRatio
#print axioms split
#print axioms jump
#print axioms boost
#print axioms charge
end Contacts
