import Std
namespace Orbit
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- A sign flip distinguishes two different axis characters.
-- Transitivity on one orbit equates the diagonal values.
theorem invariant_tensor {ι : Type} [DecidableEq ι] (Q : ι → ι → Int)
    (flip : ∀ i j, i ≠ j → Q i j = -Q i j)
    (perm : ∀ i j, Q i i = Q j j) (i j base : ι) :
    Q i j = if i = j then Q base base else 0 := by
  by_cases h : i = j
  · subst j
    simp [perm i base]
  · rw [if_neg h]
    have d := flip i j h
    omega

-- The simultaneously permuted quartet can retain its relative direction.
def wt (h : Int) (a i : Fin 4) := if a = i then h else 1
theorem quartet (h : Int) (p : Fin 4 → Fin 4)
    (inj : ∀ a i, p a = p i → a = i) (a i : Fin 4) :
    wt h (p a) (p i) = wt h a i := by
  by_cases e : a = i
  · simp [wt,e]
  · have u : p a ≠ p i := fun q => e (inj a i q)
    simp [wt,e,u]

-- Two nonzero axes. t = m^2 + d1 + d2, x,y are the two increments.
theorem contrast (t x y : Int) :
    t*(t+x+y)*(t+y) + t*(t+x+y)*(t+x)
    - t*(t+x)*(t+y) - (t+x+y)*(t+x)*(t+y)
    = -(x*y*(2*t+x+y)) := by poly

theorem axial (t x : Int) :
    t*(t+x)*t + t*(t+x)*(t+x)
    - t*(t+x)*t - (t+x)*(t+x)*t = 0 := by poly

-- Basis multiplication in Z[√2].
theorem norm (a b c d : Int) :
    (a*c+2*b*d)*(a*c+2*b*d)-2*(a*d+b*c)*(a*d+b*c)
    = (a*a-2*b*b)*(c*c-2*d*d) := by poly

-- Wilson factor for w=1+m
theorem wilson (w : Int) :
    2*w*w-(2*w+w*w-1)=(w-1)*(w-1) := by poly

theorem positive_corner (s : Int) (h : s ≤ 12) : 16-s ≥ 4 := by omega

#print axioms invariant_tensor
#print axioms quartet
#print axioms contrast
#print axioms axial
#print axioms norm
#print axioms wilson
#print axioms positive_corner

-- a,b,c,d are square roots of the positive principal kinetic coefficients.
theorem sharp_excess (a b c d : Int) :
    (a*a*b*b+a*a*c*c+a*a*d*d+b*b*c*c+b*b*d*d+c*c*d*d)
    - 6*a*b*c*d - 2*(a-b)*(a-b)*c*d =
    (a*b-c*d)*(a*b-c*d) + (a*a+b*b)*(c-d)*(c-d) := by poly

#print axioms sharp_excess

-- Telescoping clock offsets at integer tick resolution.
theorem around (p q r s : Int) :
    (1+q-p)+(1+r-q)+(1+s-r)+(1+p-s)=4 ∧
    (3+s-p)+(3+r-s)+(3+q-r)+(3+p-q)=12 := by
  constructor <;> omega

theorem four_signals (t n : Int) (h : 0 ≤ n) :
    ((0 ≤ t+3*n ∧ 0 ≤ t-n) ↔ n ≤ t) ∧
    ((0 ≤ t-3*n ∧ 0 ≤ t+n) ↔ 3*n ≤ t) := by
  constructor <;> omega

-- Recovered output probabilities have equal and opposite fringe terms.
theorem detector (s c : Int) :
    (s+c)+(s-c)+(s-c)+(s+c)=4*s := by omega
#print axioms around
#print axioms four_signals
#print axioms detector
end Orbit
