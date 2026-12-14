import Std
namespace Mass151

-- Every product between orientation classes vanishes in the square-zero test.
theorem directed {F : Type} [Zero F] [Mul F]
    (domain : ∀ x y : F, x ≠ 0 → y ≠ 0 → x*y ≠ 0)
    (forward backward : Fin 4 → F)
    (constraints : ∀ i j, forward i * backward j = 0) :
    (∀ i, forward i = 0) ∨ (∀ j, backward j = 0) := by
  by_cases h : ∀ i, forward i = 0
  · exact Or.inl h
  · right
    intro j
    by_cases e : backward j = 0
    · exact e
    · exact False.elim (h (fun i => by
        by_cases f : forward i = 0
        · exact f
        · exact False.elim (domain _ _ f e (constraints i j))))

-- The second Smith order is the complementary valuation.
theorem second (m u v : Nat) (a : m ≤ u) (b : m ≤ v) :
    m ≤ u+v-m ∧ m+(u+v-m)=u+v := by omega

theorem strictFloor (l c : Nat) (a : l ≤ 2) (b : c ≤ 1) :
    10 ≤ (6-l)+(4-c)+(4-c) ∧
    ((6-l)+(4-c)+(4-c)=10 ↔ l=2 ∧ c=1) := by omega

-- Twice the previous block-rank increment is removed by second differences.
theorem third (u a b c s2 s3 s4 : Nat)
    (h2 : s2=2*u+a) (h3 : s3=3*u+2*a+b)
    (h4 : s4=4*u+3*a+2*b+c) :
    s4+s2=2*s3+c := by omega

#print axioms directed
#print axioms second
#print axioms strictFloor
#print axioms third
end Mass151
