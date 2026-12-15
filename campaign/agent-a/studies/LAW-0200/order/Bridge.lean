import Std

namespace Bridge

-- Heights on a supplied directed walk, including the initial height.
def delay (a : Int) : List Int → Int
| [] => 0
| b :: l => b - a + delay b l

def finish (a : Int) : List Int → Int
| [] => a
| b :: l => finish b l

theorem telescopes (a : Int) (l : List Int) :
    delay a l = finish a l - a := by
  induction l generalizing a with
  | nil => simp [delay,finish]
  | cons b l ih => rw [delay,finish,ih]; omega

theorem oneTick (a b c d e s : Int) (tick : 0 < s)
    (h₁ : b-a=s) (h₂ : c-b=s)
    (h₃ : d-a=s) (h₄ : e-d=s) (h₅ : c-e=s) : False := by omega

-- Apply a representation of the additive delay group on scalar amplitudes.
-- The hypotheses hold for complex multiplication by exp(-i omega n).
def total {A : Type} (add : A → A → A) (zero : A) : List A → A
| [] => zero
| a :: l => add a (total add zero l)

theorem commonPhase {A : Type} (add : A → A → A) (zero : A)
    (phase : Int → A → A)
    (plus : ∀ t a b, phase t (add a b) = add (phase t a) (phase t b))
    (empty : ∀ t, phase t zero = zero)
    (source target : Int)
    (paths : List (List Int × A))
    (same : ∀ p ∈ paths, finish source p.1 = target) :
    total add zero (paths.map (fun p => phase (delay source p.1) p.2)) =
    phase (target-source) (total add zero (paths.map Prod.snd)) := by
  induction paths with
  | nil => simp [total,empty]
  | cons p l ih =>
    have h := same p (by simp)
    have g := ih (fun q hq => same q (by simp [hq]))
    simp only [List.map_cons,total,telescopes,h,plus]
    simp only [telescopes] at g
    rw [g]

-- Abstract action, so the proof also applies to each momentum channel separately.
theorem countBlind {A B : Type} (phase : Int → A → A) (measure : A → B)
    (unit : ∀ t a, measure (phase t a) = measure a)
    (beam : List (A × Int))
    (register : List B → Nat) :
    register (beam.map (fun v => measure (phase v.2 v.1))) =
    register (beam.map (fun v => measure v.1)) := by
  simp only [unit]

-- A loss can erase an otherwise confident reading.
theorem override (n c lost : Nat) (h : 16 ≤ c) (cap : c ≤ n) (hc : lost = c) :
    (16 ≤ c ∧ ¬ 16 ≤ c-lost) ∧ lost ≤ n := by omega

#print axioms telescopes
#print axioms oneTick
#print axioms commonPhase
#print axioms countBlind
#print axioms override
end Bridge
