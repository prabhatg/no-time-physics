import Std
namespace Action
-- Exact integer coordinates in a common unit.
theorem dropTerm {a b : Int} (h : a ≠ 0) (t : a*b=0) : b=0 := by
  exact (Int.mul_eq_zero.mp t).resolve_left h

theorem removeFactor {a b c : Int} (h : a ≠ 0) (p : a*b=a*c) : b=c := by
  have r : a*(b-c)=0 := by rw [Int.mul_sub,p];omega
  have := dropTerm h r
  omega

-- If X weights are x*s, the Y_i Z_j row forces the bond coefficient.
theorem bond {x s J w : Int} (h : x ≠ 0) (p : x*w=x*s*J) : w=s*J := by
  rw [Int.mul_assoc] at p
  exact removeFactor h p

theorem shared {a b s t J w : Int} (ha : a ≠ 0) (hb : b ≠ 0) (hj : J ≠ 0)
    (p : a*w=a*s*J) (q : b*w=b*t*J) : s=t := by
  have h : s*J=t*J := (bond ha p).symm.trans (bond hb q)
  rw [Int.mul_comm s J, Int.mul_comm t J] at h
  exact removeFactor hj h

inductive Reach {A : Type} (link : A → A → Prop) (a : A) : A → Prop where
  | base : Reach link a a
  | step {b c : A} : Reach link a b → link b c → Reach link a c

theorem universal {A : Type} (link : A → A → Prop) (x s : A → Int)
    (J w : A → A → Int) (nonzero : ∀ i, x i ≠ 0)
    (edge : ∀ i j, link i j → J i j ≠ 0 ∧
      x i*w i j=x i*s i*J i j ∧ x j*w i j=x j*s j*J i j)
    {i j : A} (path : Reach link i j) : s i=s j := by
  induction path with
  | base => rfl
  | @step b c _ e ih =>
    obtain ⟨h,p,q⟩ := edge b c e
    exact ih.trans (shared (nonzero b) (nonzero c) h p q)

theorem arbitraryThird {j k a b : Int} (hj : j ≠ 0) (hk : k=0)
    (p : j*a+k*b=0) : a=0 := by
  rw [hk,Int.zero_mul,Int.add_zero] at p
  exact dropTerm hj p

theorem uniqueDirection (cols rank nullity : Nat) (sum : rank+nullity=cols)
    (minor : cols ≤ rank+1) (energy : 0 < nullity) : nullity=1 := by omega

theorem conjugate (a b : Int) : a*a + b*b = a*a + (-b)*(-b) := by
  rw [Int.neg_mul_neg]

theorem erase (a b : Int) : (a+b)+(a-b)=2*a := by omega

def alternative (a b k x : Int) := x+k*(x-a)*(x-b)
theorem calibrated (a b k : Int) :
    alternative a b k b - alternative a b k a=b-a := by simp [alternative]

theorem different (a b k x : Int) (ha : x≠a) (hb : x≠b) (hk : k≠0) :
    alternative a b k x ≠ x := by
  unfold alternative
  intro h
  have z : k*(x-a)*(x-b)=0 := by omega
  rcases Int.mul_eq_zero.mp z with p|p
  · have := dropTerm hk p;omega
  · omega

theorem normal (s u : Int) (hu : u≠0) (p : (s*s-1)*u=0) :
    s=1 ∨ s= -1 := by
  have q := (Int.mul_eq_zero.mp p).resolve_right hu
  have z : (s-1)*(s+1)=0 := by
    rw [Int.sub_mul, Int.mul_add, Int.one_mul, Int.mul_one]
    omega
  rcases Int.mul_eq_zero.mp z with h|h <;> omega

theorem closedCharge (a b c d : Int) :
    a-b+(b-c)+(c-d)+(d-a)=0 := by omega

theorem contrast (r d q : Int) (hq : q≠0) (p : r*q=d*q) : r=d := by
  rw [Int.mul_comm r q,Int.mul_comm d q] at p
  exact removeFactor hq p

#print axioms dropTerm
#print axioms removeFactor
#print axioms bond
#print axioms shared
#print axioms universal
#print axioms arbitraryThird
#print axioms uniqueDirection
#print axioms conjugate
#print axioms erase
#print axioms calibrated
#print axioms different
#print axioms normal
#print axioms closedCharge
#print axioms contrast
end Action
