import Std

namespace Gap

-- Sums are abstract so the same proof works with exact real terms.
def total {I V : Type} [Zero V] [Add V] (f : I → V) : List I → V
  | [] => 0
  | i::r => f i + total f r

theorem sumPos {I V : Type} [Zero V] [Add V] [LT V]
    (add : ∀ {a b c d : V}, a < b → c < d → a + c < b + d)
    (right : ∀ {a b c : V}, a < b → a + c < b + c)
    (x y : I → V) (less : ∀ i, x i < y i) (i : I) (l : List I) :
    total x (i::l) < total y (i::l) := by
  induction l generalizing i with
  | nil => exact right (less i)
  | cons j l ih => exact add (less i) (ih j)

-- a and b are moving and rest excess energies. If A < B then EVERY
-- reciprocal weighted denominator at A dominates its rest term at B.
theorem binding {I V : Type} [Zero V] [Add V] [LT V] [LE V]
    (add : ∀ {a b c d : V}, a < b → c < d → a + c < b + d)
    (right : ∀ {a b c : V}, a < b → a + c < b + c)
    (mixed : ∀ {a b c d : V}, a ≤ b → c < d → a + c < b + d)
    (ir : ∀ v : V, ¬v < v)
    (a b : I → V) (w : I → V → V) (A B : V)
    (positive : ∀ i, 0 < a i + A)
    (dec : ∀ i u v, 0 < u → u < v → w i v < w i u)
    (excess : ∀ i, a i ≤ b i) (i : I) (l : List I)
    (match_eq : total (fun j => w j (a j + A)) (i::l) =
                total (fun j => w j (b j + B)) (i::l)) :
    ¬ A < B := by
  intro h
  have wrong := sumPos add right (fun j => w j (b j + B)) (fun j => w j (a j + A))
     (fun j => dec j _ _ (positive j) (mixed (excess j) h)) i l
  rw [match_eq] at wrong
  exact ir _ wrong

-- Cleared rank-one secular equation, single row in a commutative scalar ring.
theorem rival {V : Type} [Mul V] [Sub V] [OfNat V 1]
    (assoc : ∀ a b c : V, (a*b)*c = a*(b*c))
    (one : ∀ a : V, a*1 = a)
    (cancel : ∀ a b c : V, a-b=c → a-c=b)
    (d v u g t e : V) (row : d*v-e*v=u) (pole : g*t=1) :
    d*v - (u*g)*t = e*v := by
  rw [assoc,pole,one]
  exact cancel _ _ _ row

-- A counter-rotating transition can leave the two charges untouched.
theorem excitation (ng ne na : Nat) (h : 0 < ng) :
    (ng-1)+(ne+1)=ng+ne ∧
       (ne+1)+(na+1)=ne+na+2 := by omega

#print axioms binding
#print axioms rival
#print axioms excitation
end Gap
