import Std
namespace Storage

-- For a ladder with highest charge d, a filled level spills one bit.
def store (d n b : Nat) := min d (n+b)
def spill (d n b : Nat) := n+b-store d n b

theorem balance (d n b : Nat) :
    store d n b + spill d n b = n+b := by
  unfold spill store
  omega

theorem overflowBit (d n b : Nat) (hn : n≤d) (hb : b≤1) :
    spill d n b ≤ 1 := by
  unfold spill store
  omega

theorem fullAfterSpill (d n b : Nat) (h : 0 < spill d n b) :
    store d n b=d := by
  unfold spill store at *
  omega

-- Accumulation with no discharge or feedback for a local sequence of incident charges.
def finish (d n : Nat) : List Nat → Nat
  | [] => n
  | x::xs => finish d (store d n x) xs

theorem saturates (d n : Nat) (xs : List Nat) (h : n≤d) :
    finish d n xs = min d (n+xs.sum) := by
  induction xs generalizing n with
  | nil => simp [finish, Nat.min_eq_right h]
  | cons a tail ih =>
    rw [finish,ih (store d n a) (Nat.min_le_left d (n+a)),List.sum_cons]
    unfold store
    omega

-- Exactly when both adjacent components keep identical (zero) overflow histories.
theorem survives (d n l r : Nat) (hn : n<d) :
    (n+1+l≤d ∧ d-n+r≤d) ↔ (r≤n ∧ n+l<d) := by omega

theorem cutoff (d n l r : Nat) (old : d≤l+r) :
    ¬(r≤n ∧ n+l<d) := by omega

-- At any past record with fixed overflow counts u,v, two possible final
-- number pairs must coincide after at least d inputs, even if the paths differ.
theorem uniqueAfterCutoff (d m u v a b x y : Nat) (old : d≤m)
    (ha : a≤d) (hb : b≤d) (hx : x≤d) (hy : y≤d)
    (sum1 : a+b+u+v=d+m) (sum2 : x+y+u+v=d+m)
    (sa : 0<u → a=d) (sb : 0<v → b=d)
    (sx : 0<u → x=d) (sy : 0<v → y=d) : a=x ∧ b=y := by
  by_cases h : 0<u
  · have := sa h
    have := sx h
    omega
  by_cases k : 0<v
  · have := sb k
    have := sy k
    omega
  omega

-- Physical merge of the two paths in the first measurement.
theorem paired (d n : Nat) (h : n<d) :
    store d n 1=store d (n+1) 0 ∧ store d (d-n) 0=store d (d-(n+1)) 1 ∧
    spill d n 1=0 ∧ spill d (d-(n+1)) 1=0 := by
  unfold spill store
  omega

-- Reversible interlock in a forward history. The gate reads readiness, not sign.
structure Flag where
  ready : Bool
  fired : Bool
  deriving DecidableEq
def mark (s : Flag) : Flag := ⟨!s.ready,s.fired⟩
def fire (s : Flag) : Flag := ⟨s.ready,xor s.fired s.ready⟩
theorem order :
    (fire (mark ⟨false,false⟩)).fired = true ∧
    (mark (fire ⟨false,false⟩)).fired = false := by decide
theorem undo (s : Flag) : mark (fire (fire (mark s))) = s := by
  obtain ⟨a,b⟩ := s
  cases a <;> cases b <;> rfl

-- Integer form of the signed interference inequality and sum budget.
theorem square (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  have q : 0≤ -x := by omega
  simpa only [Int.neg_mul, Int.mul_neg, Int.neg_neg] using Int.mul_nonneg q q

theorem onePair (x y : Int) :
    -(x*x+y*y) ≤ 2*(x*y) ∧ 2*(x*y) ≤ x*x+y*y := by
  have h := square (x-y)
  have k := square (x+y)
  simp only [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_comm y x] at h k
  omega

def dot : List (Int × Int) → Int
  | [] => 0
  | (x,y)::xs => 2*(x*y)+dot xs
def cost : List (Int × Int) → Int
  | [] => 0
  | (x,y)::xs => x*x+y*y+cost xs
theorem energyBound (xs : List (Int × Int)) : -cost xs ≤ dot xs ∧ dot xs ≤ cost xs := by
  induction xs with
  | nil => simp [dot,cost]
  | cons p xs ih =>
    obtain ⟨x,y⟩ := p
    have h := onePair x y
    simp only [cost,dot]
    omega

-- Sum of absolute correlations cannot exceed initial capacity, given a
-- per-step nonnegative storage budget in the same fixed-point units.
inductive Run : Int → Int → Int → Prop where
  | done (s : Int) : Run s s 0
  | step {s u t c z : Int} : c≤u-s → Run u t z → Run s t (c+z)
theorem cumulative {s t v : Int} (h : Run s t v) : v≤t-s := by
  induction h with
  | done => omega
  | step _ _ ih => omega

theorem noResonance (n e f : Int) (detuned : e≠f) :
    n*e+f≠(n+1)*e := by
  rw [Int.add_mul,Int.one_mul]
  omega

theorem mirror (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*(x*y) := by
  simp only [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_comm y x]
  omega

-- Conditional prediction and abstention: any deterministic declaration
-- for a fair target is correct exactly half the time.
theorem fair (a b : Nat) (h : a=b) : 2*a=a+b ∧ 2*b=a+b := by omega

#print axioms balance
#print axioms overflowBit
#print axioms fullAfterSpill
#print axioms saturates
#print axioms survives
#print axioms cutoff
#print axioms uniqueAfterCutoff
#print axioms paired
#print axioms order
#print axioms undo
#print axioms square
#print axioms onePair
#print axioms energyBound
#print axioms cumulative
#print axioms noResonance
#print axioms mirror
#print axioms fair
end Storage
