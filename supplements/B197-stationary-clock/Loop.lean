-- Lean 4.14.0, no external dependencies. Componentwise coordinates may be real
-- or imaginary; at quarter-turn the two dark conditions are v=0 and u=v.
theorem common_dark_forces_zero {A : Type} (u v zero : A)
    (first : v = zero) (second : u = v) : u = zero ∧ v = zero :=
  ⟨second.trans first, first⟩

-- Given inverse transports, the common base state fixes all reached amplitudes.
theorem transported_equality {A B : Type} (edge : A → B) {u v : A}
    (same : u = v) : edge u = edge v := congrArg edge same
