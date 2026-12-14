import Std
namespace Spectrum

-- Abstract real-vector part of the mirror proof. No finite dimension needed.
variable {V K : Type}
def powOp (A : V → V) (x : V) : Nat → V
 | 0 => x
 | n+1 => A (powOp A x n)

theorem invisible (A : V → V) (pair : V → V → K)
    (adj : ∀ a b, pair (A a) b=pair a (A b))
    (v x : V) (scale : K → K) (zero : K)
    (eig : ∀ y, pair y (A x)=scale (pair y x))
    (z : scale zero=zero) (miss : pair v x=zero) (j : Nat) :
    pair (powOp A v j) x=zero := by
  induction j with
  | zero => exact miss
  | succ _ ih => rw [powOp,adj,eig,ih,z]

theorem sees (A B : V → V) (pair : V → V → K)
    (adj : ∀ a b, pair (A a) b=pair a (A b))
    (v x : V) (scale : K → K) (zero : K)
    (eig : ∀ y, pair y (B x)=scale (pair y x))
    (z : scale zero=zero)
    (update : pair v x=zero → B x=A x)
    (cyclic : ∃ j, pair (powOp A v j) x ≠ zero) :
    pair v x ≠ zero := by
  intro h
  obtain ⟨j,hj⟩ := cyclic
  apply hj
  apply invisible A pair adj v x scale zero _ z h
  intro y
  rw [← update h,eig]

theorem disjoint (p m : V → V) (pair : V → V → K)
    (v x y : V) (zero : K)
    (gap : pair (p x) y=pair x (m y) → pair v x=zero ∨ pair v y=zero)
    (a : pair v x ≠ zero) (b : pair v y ≠ zero)
    (scale : K → K)
    (left : pair (p x) y=scale (pair x y))
    (right : pair x (m y)=scale (pair x y)) : False := by
  exact (gap (left.trans right.symm)).elim a b

-- Scalar derivation of the gap hypothesis, for integral scaled products.
theorem rankOne (u w k a b : Int) (hk : k≠0)
    (plus : u=w+k*(a*b)) (minus : u=w-k*(a*b)) : a=0 ∨ b=0 := by
  have h : k*(a*b)=0 := by omega
  exact Int.mul_eq_zero.mp ((Int.mul_eq_zero.mp h).resolve_left hk)

theorem pinched (plus minus bright right : Int)
    (sum : plus+minus=bright) (equal : right+right=plus+minus) :
    2*right=bright := by omega

theorem oddRatio (a b j l k r : Int)
    (shell : (2*a+1)*j+(2*b+1)*k=(2*a+1)*l+(2*b+1)*r) :
    ∃ t : Int, j+k-(l+r)=2*t := by
  refine ⟨a*l+b*r-a*j-b*k,?_⟩
  simp only [Int.add_mul,Int.one_mul,Int.mul_add,Int.mul_sub,Int.mul_assoc] at *
  omega

theorem conflict (p q : Nat) (odd : (p+q)%2=1) :
    q*p+p*0=q*0+p*q ∧ p%2≠q%2 := by
  constructor
  · simp [Nat.mul_comm]
  · omega

theorem sq (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · have u : 0≤ -x := by omega
    have v := Int.mul_nonneg u u
    rw [Int.neg_mul,Int.mul_neg,Int.neg_neg] at v
    exact v

-- Pairwise merge lemma. a,b are scaled conditional means in two
-- sub-shells of sizes m,n. The RHS is the cleared variance defect.
theorem mergeIdentity (a b m n : Int) :
    (m+n)*(m*(a*a)+n*(b*b))-(m*a+n*b)*(m*a+n*b)=
    m*n*((a-b)*(a-b)) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,
    Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
  omega

theorem mergeBound (a b m n : Int) (hm : 0≤m) (hn : 0≤n) :
    (m*a+n*b)*(m*a+n*b)≤(m+n)*(m*(a*a)+n*(b*b)) := by
  have e := mergeIdentity a b m n
  have p := Int.mul_nonneg (Int.mul_nonneg hm hn) (sq (a-b))
  omega

theorem splitProduct (a b m n : Int) :
    (a*b)*(a*b)*(m*n)=(a*a*m)*(b*b*n) := by
  simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]

-- Any sequence of block additions with the one-block bound.
theorem tensorBound (mass : Nat → Nat) (p q : Nat)
    (step : ∀ i, q*mass (i+1) ≤ p*mass i) (j : Nat) :
    q^j*mass j ≤ p^j*mass 0 := by
  induction j with
  | zero => simp
  | succ j ih =>
    have a := Nat.mul_le_mul_left (q^j) (step j)
    have b := Nat.mul_le_mul_left p ih
    rw [Nat.pow_succ,Nat.pow_succ]
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm] at *
    exact Nat.le_trans a b
end Spectrum
#print axioms Spectrum.invisible
#print axioms Spectrum.sees
#print axioms Spectrum.disjoint
#print axioms Spectrum.rankOne
#print axioms Spectrum.pinched
#print axioms Spectrum.oddRatio
#print axioms Spectrum.conflict
#print axioms Spectrum.sq
#print axioms Spectrum.mergeIdentity
#print axioms Spectrum.mergeBound
#print axioms Spectrum.splitProduct
#print axioms Spectrum.tensorBound
