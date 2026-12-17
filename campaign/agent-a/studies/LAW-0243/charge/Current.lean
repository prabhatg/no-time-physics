import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Current

-- Domain X is assumed closed under the displayed operations.
variable {X : Type} (R : X → X) (A : X → X) (Q : X → X)

def conj (F G : X → X) (x : X) := F (G (F x))

theorem act (hinv : ∀ x, R (R x) = x) (x : X) :
    conj R Q (R x) = R (Q x) := by simp only [conj, hinv]

def power (f : X → X) : ℕ → X → X
  | 0 => id
  | n+1 => fun x => f (power f n x)

theorem iterate (hinv : ∀ x, R (R x) = x) (x : X) (n : ℕ) :
    power (conj R A) n (R x) = R (power A n x) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [power, ih, act R A hinv]

theorem moment (B : X → X → ℝ) (hinv : ∀ x, R (R x) = x)
    (hiso : ∀ x y, B (R x) (R y) = B x y) (x : X) (n : ℕ) :
    B (conj R Q (R x)) (power (conj R A) n (conj R Q (R x))) =
    B (Q x) (power A n (Q x)) := by
  rw [act R Q hinv, iterate R A hinv, hiso]

theorem forwardCharge (hinv : ∀ x, R (R x) = x) :
    conj R id = id := by
  funext x
  exact hinv x

theorem divergence (k ω : ℝ) :
    -ω*(ω^2 + (k^2 - ω^2)) + k*(k*ω) = 0 ∧
    -ω*(ω*k) + k*(k^2 - (k^2 - ω^2)) = 0 := by
  constructor <;> ring

theorem traceShift (q a : ℝ) : 3*a*q^2 = -q^2*(-6*a)/2 := by ring


#print axioms act
#print axioms iterate
#print axioms moment
#print axioms forwardCharge
#print axioms divergence
#print axioms traceShift
end Current
