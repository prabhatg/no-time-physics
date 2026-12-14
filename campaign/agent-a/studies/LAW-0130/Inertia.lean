import Std
namespace Inertia

-- Integer form of the isolated exchange condition, with denominators cleared.
theorem stiff (c d j : Int) (nz : j ≠ 0) (h : c*j + d*(-j) = 0) : c=d := by
  rw [Int.mul_neg] at h
  have h' : (c-d)*j=0 := by rw [Int.sub_mul]; omega
  by_cases u : c-d=0
  · omega
  · exact False.elim (Int.mul_ne_zero u nz h')

theorem pairReversal (c d j k : Int) (nz : j ≠ 0)
    (l : c*j + d*(-j) + k=0) (r : c*(-j) + d*j + k=0) : c=d ∧ k=0 := by
  rw [Int.mul_neg] at l r
  exact ⟨stiff c d j nz (by rw [Int.mul_neg]; omega),by omega⟩

theorem measured (c d j k e : Int) (e1 : (c-d)*j+k ≤ e) (e2 : -(c-d)*j+k ≥ -e)
    (e3 : -(c-d)*j+k ≤ e) (e4 : (c-d)*j+k ≥ -e) :
    -e ≤ (c-d)*j ∧ (c-d)*j ≤ e := by
  rw [Int.neg_mul] at e2 e3; omega

inductive Path {α : Type} (R : α → α → Prop) : α → α → Prop where
  | stay (x) : Path R x x
  | step {x y z} : R x y → Path R y z → Path R x z

theorem connected {α : Type} {R : α → α → Prop} (k : α → Int)
    (exchange : ∀ x y, R x y → ∃ j : Int, j ≠ 0 ∧ k x*j+k y*(-j)=0)
    {x y} (p : Path R x y) : k x=k y := by
  induction p with
  | stay => rfl
  | step h _ ih =>
    obtain ⟨j,nz,e⟩ := exchange _ _ h
    exact (stiff _ _ j nz e).trans ih

theorem component {α : Type} {R : α → α → Prop} (k : α → Int)
    (exchange : ∀ x y, R x y → ∃ j : Int, j ≠ 0 ∧ k x*j+k y*(-j)=0)
    (root : α) (all : ∀ x, Path R x root) : ∀ x y, k x=k y := by
  intro x y
  exact (connected k exchange (all x)).trans (connected k exchange (all y)).symm

theorem fluxSum (k : Int) (l : List Int) :
    (l.map (fun p => k*p)).sum = k*l.sum := by
  induction l with
  | nil => simp
  | cons x l ih => simp only [List.map_cons,List.sum_cons,ih,Int.mul_add]

theorem commonFlux (k : Int) (l : List Int) (balance : l.sum=0) :
    (l.map (fun p => k*p)).sum=0 := by rw [fluxSum,balance,Int.mul_zero]

theorem polarization (s : α → α → Int) (symm : ∀ i j, s i j=s j i)
    (diag : ∀ i, s i i=0)
    (mix : ∀ i j, s i i+s i j+s j i+s j j=0) : ∀ i j, s i j=0 := by
  intro i j
  have h:=mix i j
  rw [diag i,diag j,symm j i] at h
  omega

theorem collective (n m : Int) (h : m=25*(n-1)) :
    (m+9)-9*n=16*(n-1) := by omega

theorem blind (n : Int) (h : n≥6) : 25*9≤2*(25*(n-1)) ∧ 25*9>2*25 := by omega

theorem reciprocal (k a b : Int) : a*(k*b)=b*(k*a) := by
  rw [Int.mul_left_comm a k,Int.mul_left_comm b k,Int.mul_comm a b]

theorem bilinear (p w q : Int) : p*(q*w)=(q*p)*w := by
  rw [Int.mul_left_comm,Int.mul_assoc]


theorem fluxLoop (n : Int) :
    (n+2)*(n+2)+2*((n-1)*(n-1))=3*(n*n)+6 := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.sub_mul,Int.one_mul,Int.mul_one,
    Int.mul_comm n 2]; omega

#print axioms stiff
#print axioms pairReversal
#print axioms measured
#print axioms connected
#print axioms component
#print axioms fluxSum
#print axioms commonFlux
#print axioms polarization
#print axioms collective
#print axioms blind
#print axioms reciprocal
#print axioms bilinear
#print axioms fluxLoop
end Inertia
