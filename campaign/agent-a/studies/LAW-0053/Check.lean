import Std
namespace Energy
theorem closedBoundary (j a b : Int) :
    (3*j-a-b)+a+b=3*j := by omega
theorem fullError (e f g : Int) (he : -6 ≤ e ∧ e ≤ 6)
    (hf : -6 ≤ f ∧ f ≤ 6) (hg : -6 ≤ g ∧ g ≤ 6) :
    -18 ≤ e+f+g ∧ e+f+g ≤ 18 := by omega
theorem contrast (e f : Int) (he : -6 ≤ e ∧ e ≤ 6) (hf : -6 ≤ f ∧ f ≤ 6) :
    3588 ≤ (10000+e)-(6400+f) ∧ (10000+e)-(6400+f) ≤ 3612 := by omega
theorem noUniformRecovery (read : Int → Int → Int → Int) :
    ¬ (let x := read 10000 8000 8000
       (-6 ≤ x ∧ x ≤ 6) ∧ (1194 ≤ x ∧ x ≤ 1206)) := by
  dsimp
  omega
end Energy
