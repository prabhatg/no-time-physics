import Std

-- Equalities are equations for signed, unwrapped advances.
theorem exactRates (a b c : Int) (first : a + b = c) (second : a + c = 2*b) :
    b = 2*a ∧ c = 3*a := by omega

-- At a finite rotor, the observations constrain only residues.
theorem select17 (a b l r : Int)
    (hop : (l-r)%17 = 0)
    (first : (a+b-l)%17 = 0) (second : (a+r-2*b)%17 = 0) :
    (b-2*a)%17 = 0 ∧ (l-3*a)%17 = 0 ∧ (r-3*a)%17 = 0 := by omega

theorem admissible17 (a : Int) :
    (a + 2*a - 3*a)%17 = 0 ∧ (a + 3*a - 2*(2*a))%17 = 0 := by omega

theorem oneReactionFreedom (a b : Int) :
    (a+b-(a+b))%17 = 0 ∧ (a+(a+b)-2*b)%17 = (2*a-b)%17 := by omega

theorem invisibleTurn (a : Int) : (a+17)%17 = a%17 := by omega

-- Operational product-state tests fix the compound residues at one fixed label.
theorem separatedRates17 (a b c x y z : Int)
    (first : (x-c)%17 = 0) (second : (y-z)%17 = 0)
    (ab : (x-a-b)%17 = 0) (ac : (y-a-c)%17 = 0) (bb : (z-2*b)%17 = 0) :
    (b-2*a)%17 = 0 ∧ (c-3*a)%17 = 0 := by omega
