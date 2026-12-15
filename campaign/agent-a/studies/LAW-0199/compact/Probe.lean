import Std
namespace Probe

-- Integer current of a charged source through any cut. Rounding an
-- added curl is another integer circulation.
theorem cut (f g : List Int) (total : f.sum=1) (cycles : g.sum=0) :
    f.sum+g.sum=1 := by omega

theorem hasCurrent (l : List Int) (unit : l.sum=1) :
    ∃ x ∈ l, x ≤ -1 ∨ 1 ≤ x := by
  induction l with
  | nil => simp at unit
  | cons x xs ih =>
    by_cases hx : x=0
    · simp only [hx, List.sum_cons, Int.zero_add] at unit
      obtain ⟨y,h,k⟩ := ih unit
      exact ⟨y, List.mem_cons_of_mem _ h,k⟩
    · exact ⟨x,by simp,by omega⟩

-- Common denominator 8q. Distance to nearest integer at all four
-- incident plaquettes cannot be strictly below one eighth.
theorem branch (q n f a b c d : Int) (_pos : 0<q)
    (flux : -4*q≤f ∧ f≤4*q) (present : n≤ -8*q ∨ 8*q≤n)
    (balance : f=n+a+b+c+d)
    (h : -q<a ∧ a<q ∧ -q<b ∧ b<q ∧ -q<c ∧ c<q ∧ -q<d ∧ d<q) :
    False := by omega

theorem separate (r s lo hi : Nat) (hs : r+2≤s)
    (near : lo≤2*r+1) (far : 2*s≤hi) : lo+2<hi := by omega

theorem manyGood (n bad cost : Nat) (x : 3200*bad≤cost)
    (budget : cost≤1600*n) : n≤2*(n-bad) := by omega

-- If m is a square weight denominator, 0 ≤ r ≤ 1 is the modulus of
-- the conditional angular mean, recorded in integer ticks t.
theorem fisher (I r t : Nat) (bound : r*r≤I*(t*t-r*r)) :
    (I+1)*(r*r)≤I*(t*t) := by
  by_cases h : t*t≤r*r
  · rw [Nat.sub_eq_zero_of_le h,Nat.mul_zero] at bound
    rw [Nat.eq_zero_of_le_zero bound, Nat.mul_zero]
    exact Nat.zero_le _
  rw [Nat.mul_sub] at bound
  have b := Nat.mul_le_mul_left I (Nat.le_of_not_ge h)
  rw [Nat.add_mul,Nat.one_mul]
  omega

-- A column of the proposed lifting tube. Three move types.
theorem layer (x y z w : Nat) (a : x≤w) (b : y≤w) (c : z≤w) :
    x+y+z ≤ 3*w := by omega

-- Sum of endpoint charge around a plaquette vanishes and a
-- gauge transformation of a clipped real curl leaves integer winding.
theorem curl (a b c d p q r s : Int) :
    (a+q-p)+(b+r-q)+(c+s-r)+(d+p-s)=a+b+c+d := by omega

#print axioms cut
#print axioms hasCurrent
#print axioms branch
#print axioms separate
#print axioms manyGood
#print axioms fisher
#print axioms layer
#print axioms curl
end Probe
