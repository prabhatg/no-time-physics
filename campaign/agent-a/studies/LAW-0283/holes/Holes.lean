import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Holes

-- Given the Grassmann budget, a parity-compatible term has
-- d = 2M - number_of_vertices = 2k. The t power lost is 8k.
theorem budget (M a b c m k : ℕ)
    (old : 8*M = 7*a + 4*c + 2*b + 2*m)
    (pair : a + c + 2*k = 2*M) :
    3*a+2*b+2*m = 8*k := by omega

theorem single (a m k : ℕ) (charge : 3*a+2+2*m = 8*k) :
    k ≥ 1 ∧ (k = 1 → (a=0 ∧ m=3) ∨ (a=2 ∧ m=0)) := by omega

theorem pair (a m k : ℕ) (charge : 3*a+4+2*m = 8*k) :
    k ≥ 1 ∧ (k = 1 → a=0 ∧ m=2) := by omega

theorem first (b a m k : ℕ) (charge : 3*a+2*b+2*m = 8*k)
    (p : 1 ≤ b) (q : b ≤ 3) : 2*b < 8*k := by omega

theorem onlyPath (r s n : ℕ) (lo : 0 < r) (hi : 0 < s)
    (holes : r+s+n=2) : r=1 ∧ s=1 ∧ n=0 := by omega

-- Same free center, distinct old holes. Twice the lifted factor.
theorem joint (x y u v : ℤ) :
    64 * (2*(x*v+y*u)+3*(x*u+y*v))
    = 128*(x+y)*(u+v)+64*(x*u+y*v) := by ring

theorem repeated (x y : ℤ) :
    192*(x*(x-1)+y*(y-1)+2*x*y)
    = 192*(x+y)*(x+y-1) := by ring

theorem slopeWitness (s t : ℤ) (hs : s = 1) (ht : t = -1) :
    128*s*t = -128 := by rw [hs,ht]; decide

#print axioms budget
#print axioms single
#print axioms pair
#print axioms first
#print axioms onlyPath
#print axioms joint
#print axioms repeated
#print axioms slopeWitness
end Holes
