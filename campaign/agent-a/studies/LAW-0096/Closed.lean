import Std
namespace Closed

-- All required commutations are explicit. A basis change preserves any finite word.
theorem words {X Y : Type} (w : X → Y) (a : X → X) (b : Y → Y)
    (ha : ∀ x, b (w x)=w (a x)) (x : X) (n : Nat) :
    Nat.repeat b n (w x) = w (Nat.repeat a n x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [Nat.repeat,ih,ha]

-- Injectivity prevents a reversible closed device from merging two histories.
theorem retain {X Y : Type} (f : X → Y) (g : Y → X)
    (left : ∀ x, g (f x)=x) (x y : X) (h : x≠y) : f x≠f y := by
  intro same
  apply h
  rw [← left x, same, left]

-- Exact no-write result for a conserved Boolean. A mutable flag must fail this premise.
theorem conserved {X : Type} (f : X → X) (seen : X → Bool)
    (stable : ∀ x, seen (f x)=seen x) (x : X) (n : Nat) :
    seen (Nat.repeat f n x)=seen x := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [Nat.repeat,stable,ih]

-- Recurrence of the recorded probability in specified fixed point units is an input.
theorem noPermanent (p : Nat → Int) (lo high : Int)
    (gap : lo < high) (returns : ∀ m, ∃ n, n ≥ m ∧ p n ≤ lo) :
    ¬ ∃ k, ∀ n, n ≥ k → p n ≥ high := by
  rintro ⟨k,hk⟩
  obtain ⟨n,hn,h⟩ := returns k
  have := hk n hn
  omega

-- Product-mixture witness contributions, common denominator.
theorem sumNonnegative (d : List Int) (pos : ∀ x ∈ d, x ≥ 0) :
    d.sum ≥ 0 := by
  induction d with
  | nil => simp
  | cons x t ih =>
    have hh := pos x (by simp)
    have ht := ih (fun y hy => pos y (by simp [hy]))
    simp only [List.sum_cons]
    omega

theorem witness (d : List Int) (pos : ∀ x ∈ d, x ≥ 0) (v : Int) (h : v < 0) :
    d.sum ≠ v := by
  have := sumNonnegative d pos
  omega

theorem kinetic (u v w x y z e : Int) (a : u+v+w=e) (b : x+y+z=e) :
    x-u= (v-y)+(w-z) := by omega

-- A single predictor deprived of the visit index, in millionths.
theorem minimax (a b y e : Int) (l : y-a≤e) (r : b-y≤e) : b-a≤2*e := by omega
theorem visit (a b y : Int) (l : a ≤ 14620) (r : b ≥ 937997) :
    y-a≥461689 ∨ b-y≥461689 := by omega

-- At fixed total mass, proper transfer imbalance equals change in mass defect.
theorem binding (u v a b total q r : Int) (h : a=u-q) (k : b=v+r) :
    (a+b-total)-(u+v-total)=r-q := by omega

theorem mass_step (a b q radius : Int) (h : a-b=q) :
    (2*radius*a-a*a)-(2*radius*b-b*b)=q*(2*radius-a-b) := by
  rw [← h]
  simp only [Int.sub_mul,Int.mul_sub]
  rw [Int.mul_comm a (2*radius),Int.mul_comm b (2*radius),Int.mul_comm b a]
  omega

-- Finite cyclic copy and its inverse, all memory contents and labels.
theorem bit : ∀ i j : Fin 2, (i.val+j.val+2-i.val)%2=j.val := by decide
theorem trit : ∀ i j : Fin 3, (i.val+j.val+3-i.val)%3=j.val := by decide
end Closed
#print axioms Closed.words
#print axioms Closed.retain
#print axioms Closed.conserved
#print axioms Closed.noPermanent
#print axioms Closed.sumNonnegative
#print axioms Closed.witness
#print axioms Closed.kinetic
#print axioms Closed.minimax
#print axioms Closed.visit
#print axioms Closed.binding
#print axioms Closed.mass_step
#print axioms Closed.bit
#print axioms Closed.trit
