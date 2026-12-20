import Mathlib.LinearAlgebra.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Junction
noncomputable section

-- A finite sum of modes with nonzero bases cannot vanish at all positive
-- integers unless its zeroth value also vanishes. No distinctness needed.
section Spectrum
variable {K : Type} [Field K]
def moments : List (K × K) → ℕ → K
  | [], _ => 0
  | (c,x)::xs, k => c*x^k + moments xs k

def remove (z : K) (xs : List (K × K)) : List (K × K) :=
  xs.map (fun p => (p.1*(p.2-z),p.2))

theorem difference (z : K) (xs : List (K × K)) (k : ℕ) :
    moments (remove z xs) k = moments xs (k+1) - z*moments xs k := by
  induction xs with
  | nil => simp [remove,moments]
  | cons p xs h =>
    rcases p with ⟨a,x⟩
    change a*(x-z)*x^k + moments (remove z xs) k = _
    rw [h]
    simp only [moments,pow_succ]
    ring

theorem recurrence (xs : List (K × K))
    (nz : ∀ p ∈ xs, p.2 ≠ 0)
    (h : ∀ k : ℕ, moments xs (k+1) = 0) : moments xs 0 = 0 := by
  induction n : xs.length generalizing xs with
  | zero =>
    have h0 := List.length_eq_zero_iff.mp n
    rw [h0]; rfl
  | succ m ih =>
    cases xs with
    | nil => simp at n
    | cons p ys =>
      rcases p with ⟨a,x⟩
      have hx : x ≠ 0 := nz (a,x) (by simp)
      have len : (remove x ys).length = m := by simpa [remove] using n
      have ok : ∀ p ∈ remove x ys, p.2 ≠ 0 := by
        intro p hp
        obtain ⟨q,hq,rfl⟩ := List.mem_map.mp hp
        exact nz q (by simp [hq])
      have aux (k : ℕ) : moments (remove x ys) k =
          moments ((a,x)::ys) (k+1) - x*moments ((a,x)::ys) k := by
        rw [difference]
        simp only [moments,pow_succ]
        ring
      have vanish (k : ℕ) : moments (remove x ys) (k+1) = 0 := by
        rw [aux, h (k+1), h k]; ring
      have zero := ih (remove x ys) ok vanish len
      rw [aux, h 0, zero_sub, neg_eq_zero, mul_eq_zero] at zero
      exact zero.resolve_left hx

theorem finite_obstruction (xs : List (K × K))
    (nz : ∀ p ∈ xs, p.2 ≠ 0) (mass : moments xs 0 ≠ 0) :
    ¬ (∀ k : ℕ, moments xs (k+1) = 0) :=
  fun h => mass (recurrence xs nz h)

theorem list_times (l : List K) (y : K) :
    (l.map (fun v => v*y)).sum = l.sum*y := by
  induction l with
  | nil => simp
  | cons a l ih => simp [ih,add_mul]

theorem sine_ladder (x y : K) (n : ℕ) :
    (x-y)*(List.range n |>.map (fun i => x^i*y^(n-1-i)) |>.sum) = x^n-y^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have aux : (List.range n).map (fun i => x^i*y^(n+1-1-i)) =
        ((List.range n).map (fun i => x^i*y^(n-1-i))).map (fun z => z*y) := by
      rw [List.map_map]
      apply List.map_congr_left
      intro i hi
      have il := List.mem_range.mp hi
      change x^i*y^(n+1-1-i) = x^i*y^(n-1-i)*y
      rw [show n+1-1-i=n-1-i+1 by omega, pow_succ, mul_assoc]
    rw [List.range_succ, List.map_append, List.sum_append, aux]
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,Nat.add_sub_cancel,
      Nat.sub_self,pow_zero,mul_one,add_zero]
    rw [list_times]
    rw [pow_succ x,pow_succ y]
    linear_combination y*ih
end Spectrum

variable (a b c d s x y z u v w t : ℝ)
def f (s d x y z : ℝ) := s*(x+y+z)+d*(x*y+x*z+y*z)
def gap (a b d s : ℝ) :=
    f s d a a a*(f s d a b b)^3 - f s d b b b*(f s d a a b)^3
theorem factor :
    gap a b d s = 3*(a-b)^3*(s^2-d^2*a*b)*(d*(a+b)+s)*(d*a*b+s*(a+b)) := by
  unfold gap f
  ring
theorem reversal (ha : 0<a) (hb : a<b) (hd : 0≤d) (hs : 0<s) :
    0 < gap a b d s ↔ s^2 < d^2*a*b := by
  rw [factor]
  have h : 0<b := ha.trans hb
  have n : 3*(a-b)^3 < 0 := by
    rw [show a-b= -(b-a) by ring,neg_pow]
    simp only [show (-1:ℝ)^3= -1 by norm_num]
    have g : 0 < (b-a)^3 := pow_pos (sub_pos.mpr hb) 3
    nlinarith
  rw [mul_pos_iff_of_pos_right (by positivity : 0<d*a*b+s*(a+b)),
      mul_pos_iff_of_pos_right (by positivity : 0<d*(a+b)+s),
      show (0 < 3*(a-b)^3*(s^2-d^2*a*b)) ↔ (s^2-d^2*a*b < 0) from by
        constructor
        · intro hp
          by_contra! hx
          exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg n.le hx)) hp
        · exact mul_pos_of_neg_of_neg n, sub_neg]
theorem flat :
    gap a b 0 s = 3*(a-b)^3*s^4*(a+b) := by rw [factor]; ring

def alt (p q r t u v w z : ℝ) := z-w-v+u-t+r+q-p
theorem pair_free (j k l : ℝ) :
    alt a (a+x) (a+y) (a+x+y+j) (a+z) (a+x+z+k) (a+y+z+l)
      (a+x+y+z+j+k+l+t) = t := by unfold alt; ring

theorem bias : (x+a+b)-2*(y+a+2*b)+(z+a+3*b)=x-2*y+z := by ring
theorem local_balance (hx : x ≠ 0) (hy : y ≠ 0) :
    x*(a*(min x y /x))=y*(a*(min y x /y)) := by
  rw [min_comm y x];field_simp
theorem parallel : a/2+a/2=a := by ring
theorem thermal_reference (ha : a ≠ 0) (hb : b ≠ 0) (hy : y ≠ 0) :
    ((a*x)/(b*y))/(a/b)=x/y := by field_simp;ring
theorem clock_rescaling (h : x*t^2 = a) :
    (x*y^2)*t^2=a*y^2 := by rw [← h];ring
theorem inverse_pair (hx : x ≠ 0) (hy : y ≠ 0) :
    x/y*(y/x)=1 := by field_simp
theorem covariance_shift :
    (a+b+c)^2-(a^2+b^2+c^2)=2*(a*b+a*c+b*c) := by ring
theorem energy_work : (a+b)-(a+c)=b-c := by ring
end
end Junction
#print axioms Junction.difference
#print axioms Junction.recurrence
#print axioms Junction.finite_obstruction
#print axioms Junction.sine_ladder
#print axioms Junction.factor
#print axioms Junction.reversal
#print axioms Junction.flat
#print axioms Junction.pair_free
#print axioms Junction.bias
#print axioms Junction.local_balance
#print axioms Junction.parallel
#print axioms Junction.thermal_reference
#print axioms Junction.clock_rescaling
#print axioms Junction.inverse_pair
#print axioms Junction.covariance_shift
#print axioms Junction.energy_work
#print axioms Junction.list_times

namespace OrderProof
open Matrix
theorem triangular {n : ℕ} (A : Matrix (Fin n) (Fin n) ℚ) (c : ℚ)
    (h : ∀ i j, i < j → A i j = 0) (d : ∀ i, A i i=c) :
    A.det = c^n := by
  rw [Matrix.det_of_lowerTriangular A (fun {i j} h' => h i j h')]
  simp [d]

def level (i : Fin 21) : ℕ := if i.val<9 then 0 else if i.val<12 then 1 else 2
def vector (i : Fin 21) : ℤ := if i.val<9 then 1 else if i.val<12 then 0 else -1
def entry (i j : Fin 21) : ℤ := if i=j then -9 else if level i=level j then 0
    else if level i+level j=2 then -1 else 4
def special : Matrix (Fin 21) (Fin 21) ℤ := Matrix.of entry
set_option maxRecDepth 8000 in
set_option maxHeartbeats 5000000 in
theorem rows : ∀ i : Fin 21, (∑ j : Fin 21, entry i j * vector j)=0 := by
  decide +kernel

theorem zeroDet : special.det=0 := by
  apply Matrix.exists_mulVec_eq_zero_iff.mp
  refine ⟨vector, ?_, ?_⟩
  · intro h
    have hv := congrFun h 0
    change (1:ℤ) = 0 at hv
    contradiction
  · funext i
    exact rows i

theorem resonant (a m : ℚ) (h : a=32+64*m) :
    -(1/2+m)+a/64 = 0 := by rw [h];ring
theorem phaseUnits (p n : ℤ) : (p-n)*2 = 2*p-2*n := by ring
theorem damping (x d : ℝ) (hd : 0<d) : 0 < x*x+d*d := by
  nlinarith [sq_nonneg x]
theorem zeroNoFinite (w p : ℝ) (hp : 0<p) : w * 0 ≠ p := by linarith
end OrderProof
#print axioms OrderProof.triangular
#print axioms OrderProof.rows
#print axioms OrderProof.zeroDet
#print axioms OrderProof.resonant
#print axioms OrderProof.phaseUnits
#print axioms OrderProof.damping
#print axioms OrderProof.zeroNoFinite
