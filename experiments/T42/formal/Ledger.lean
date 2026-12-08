import Std.Tactic

theorem emission (E ks kr : Int) :
     ks + (E-ks) = E ∧ ks + kr + (E-ks-kr) = E := by omega
