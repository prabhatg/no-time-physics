import Std
namespace Wall

-- Charges and eighth-units of density. No finite cutoff.
theorem gauss (a b c d : Int) :
    (a-d)+(b-a)+(c-b)+(d-c)=0 := by omega

theorem unique (n j n' j' : Int) (h : 4*n+j=4*n'+j')
    (a : 0≤j) (b : j<4) (c : 0≤j') (d : j'<4) :
    n=n' ∧ j=j' := by omega

theorem relabel (n k j offset : Int) :
    8*(n-k)+2*j+(offset+8*k)=8*n+2*j+offset := by omega

theorem quarter (n m j : Int) : 8*n+2*j+2 ≠ 8*m+2*j := by omega

theorem tagBlind {A : Type} (p q : A → Int) (w : A → Int)
    (support : ∀ i, p i = 0 ∨ q i = 0) (L : List A) :
    (L.map (fun i => p i*w i*q i)).sum = 0 := by
  induction L with
  | nil => rfl
  | cons i l ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    rcases support i with h|h <;> simp [h]

-- Shortest path in the lifted chain, including diagonal steps.
inductive Path (start : Int) : Nat → Int → Prop where
  | zero : Path start 0 start
  | step {n : Nat} {a b : Int} : Path start n a →
      a-1 ≤ b → b ≤ a+1 → Path start (n+1) b

theorem bound {s t : Int} {n : Nat} (h : Path s n t) :
    s - (n:Int) ≤ t ∧ t ≤ s+(n:Int) := by
  induction h with
  | zero => omega
  | step _ _ _ ih => omega

theorem fourth {n : Nat} (h : Path 0 n 4) : 4 ≤ n := by
  have := bound h
  omega

theorem cut (l r : Int) (h : l ≤ 3) (edge : r ≤ l+1)
    (forbidden : ¬(l=3 ∧ r=4)) : r ≤ 3 := by omega

-- Real and imaginary components in a common exact rational unit.
theorem spectral (x y : Int) :
    x*x + y*y = x*x + (-y)*(-y) := by rw [Int.neg_mul_neg]

theorem quadrature (a b c d : Int) :
    (a-d)^2+(b+c)^2-((a+d)^2+(b-c)^2) = 4*(b*c-a*d) := by
  simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  simp only [Int.mul_comm d a, Int.mul_comm c b]
  omega

-- A positive rank one addition has new bottom <= old middle and
-- new top >= old top. A subtraction gives the other disjunct.
theorem spacing (mid top low' high' cap : Int)
    (a : cap < mid) (b : cap < top-mid)
    (interlace : (low' ≤ mid ∧ top ≤ high') ∨ (low' ≤ 0 ∧ mid ≤ high')) :
    cap < high'-low' := by omega

theorem grid (trueErr sampled radius target : Int)
    (lipschitz : sampled ≤ trueErr+radius)
    (excess : target+radius < sampled) : target < trueErr := by omega

#print axioms gauss
#print axioms unique
#print axioms relabel
#print axioms quarter
#print axioms tagBlind
#print axioms bound
#print axioms fourth
#print axioms cut
#print axioms spectral
#print axioms quadrature
#print axioms spacing
#print axioms grid
end Wall
