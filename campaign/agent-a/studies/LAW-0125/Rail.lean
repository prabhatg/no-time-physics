import Std
namespace Rail
-- A walk with arbitrary reversals and optional idle steps.
inductive Walk : Nat → Nat → Nat → Prop
| here (j : Nat) : Walk j j 0
| hop {i j k n : Nat} : Walk i j n → k≤j+1 → j≤k+1 → Walk i k (n+1)

theorem speed {i k n : Nat} (w : Walk i k n) : i≤k+n ∧ k≤i+n := by
  induction w with
  | here => omega
  | hop _ _ _ ih => omega

theorem crossing {i k n c : Nat} (w : Walk i k n) (l : i≤c) (r : c<k) :
    ∃ a b, Walk i c a ∧ Walk (c+1) k b ∧ a+1+b=n := by
  induction w with
  | here => omega
  | @hop j k n prev h g ih =>
    by_cases t : c<j
    · obtain ⟨a,b,w₁,w₂,e⟩ := ih t
      exact ⟨a,b+1,w₁,Walk.hop w₂ h g,by omega⟩
    · have eq : j=c := by omega
      have ek : k=c+1 := by omega
      subst j; subst k
      exact ⟨n,0,prev,Walk.here _,by omega⟩

theorem backwards {i k n : Nat} (w : Walk i k n) :
    ∀ j a, Walk j k a → Walk j i (a+n) := by
  induction w with
  | here => intro j a z; exact z
  | @hop _ _ n _ h g ih =>
    intro j a z
    have t := ih j (a+1) (Walk.hop z g h)
    rwa [show a+1+n=a+(n+1) by omega] at t

theorem beforeReset {i k n c : Nat} (w : Walk i k n) (l : k≤c) (r : c<i) :
    ∃ a b, Walk k c a ∧ Walk (c+1) i b ∧ a+1+b=n := by
  have z := backwards w k 0 (Walk.here k)
  rw [Nat.zero_add] at z
  exact crossing z l r

theorem order {b d k n : Nat} (w : Walk 0 k n) (on : b+2+d≤k) :
    ∃ a t, Walk 0 b a ∧ Walk (b+1) k t ∧ a+1+t=n ∧ d+1≤t := by
  obtain ⟨a,t,y,z,e⟩ := crossing w (Nat.zero_le b) (by omega)
  have := speed z
  exact ⟨a,t,y,z,e,by omega⟩

-- Jacobi recurrence: the first site determines a finite eigenvector.
variable {K : Type}
def Sol (f : K → K) (g : Nat → K → K → K) (N : Nat) (x : Nat → K) : Prop :=
  x 1=f (x 0) ∧ ∀ j, j+2<N → x (j+2)=g j (x j) (x (j+1))

theorem endpoint {f : K → K} {g : Nat → K → K → K} {N : Nat}
    {x y : Nat → K} (hx : Sol f g N x) (hy : Sol f g N y)
    (first : x 0=y 0) (i : Nat) (hi : i<N) : x i=y i := by
  suffices pair : ∀ j, j<N → x j=y j ∧ (j+1<N → x (j+1)=y (j+1)) from
    (pair i hi).1
  intro j
  induction j with
  | zero => exact fun _ => ⟨first,fun _ => by rw [hx.1,hy.1,first]⟩
  | succ j ih =>
    intro h
    obtain ⟨a,b⟩ := ih (by omega)
    refine ⟨b h,?_⟩
    intro t
    rw [hx.2 j t,hy.2 j t,a,b h]

theorem reflected {f : K → K} {g : Nat → K → K → K} {N : Nat}
    {x : Nat → K} {scale : K → K} (hx : Sol f g N (fun i => x (N-1-i)))
    (hy : Sol f g N (fun i => scale (x i))) (first : x (N-1)=scale (x 0))
    (i : Nat) (hi : i<N) : x (N-1-i)=scale (x i) :=
  endpoint hx hy first i hi

def firstMass (x : Nat → Nat) (n : Nat) := ((List.range n).map x).sum

theorem balance (x : Nat → Nat) (n : Nat)
    (sym : ∀ i, i<n → x i=x (2*n-1-i)) :
    firstMass x n=firstMass (fun i => x (2*n-1-i)) n := by
  unfold firstMass
  congr 1
  apply List.map_congr_left
  intro i h
  exact sym _ (List.mem_range.mp h)

-- For a uniform distribution of origins, the same signed opportunity bound.
theorem window (good total integral : Int)
    (avg : 3*total≤8*integral) (split : 4*integral≤total+3*good) :
    total≤6*good := by omega

theorem half (a b t : Int) (pair : a=b) (all : t=a+b) : 2*b=t := by omega

theorem budget (r k : Nat) (h : k≤r) :
    2*k+(2*r-2*k)=2*r := by omega

theorem pay (r k : Nat) (win : r<2*k) :
    r≤2*k-1 ∧ (2*k-1)+1=2*k := by omega

theorem companion (r k : Nat) (win : 2*r<2*k) :
    2*r≤2*k-2 ∧ (2*k-2)%2=0 := by omega

theorem parity (i j : Nat) (same : i%2=j%2) : i≠j+1 := by omega

theorem current (p : Int) : p+(-p)=0 := by omega
end Rail
#print axioms Rail.speed
#print axioms Rail.crossing
#print axioms Rail.backwards
#print axioms Rail.beforeReset
#print axioms Rail.order
#print axioms Rail.endpoint
#print axioms Rail.reflected
#print axioms Rail.balance
#print axioms Rail.window
#print axioms Rail.half
#print axioms Rail.budget
#print axioms Rail.pay
#print axioms Rail.companion
#print axioms Rail.parity
#print axioms Rail.current
