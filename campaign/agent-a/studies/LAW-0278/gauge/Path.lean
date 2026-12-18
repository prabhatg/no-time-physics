import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
namespace Endpoint
def variation {V : Type} (α : V → ℝ) (u : V) : List V → ℝ
  | [] => 0
  | v :: vs => α v - α u + variation α v vs
def finish {V : Type} (u : V) : List V → V
  | [] => u
  | v :: vs => finish v vs
theorem telescope {V : Type} (α : V → ℝ) (u : V) (vs : List V) :
    variation α u vs = α (finish u vs) - α u := by
  induction vs generalizing u with
  | nil => simp [variation,finish]
  | cons v vs ih =>
    rw [variation,finish,ih]
    ring
-- Any sum of path derivatives with one shared endpoint factor.
theorem wardSum (f : ℝ) (w : List ℝ) :
    (w.map (fun x => f*x)).sum = f*w.sum := by
  induction w with
  | nil => simp
  | cons u us ih => simp [ih,mul_add]
end Endpoint
#print axioms Endpoint.telescope
#print axioms Endpoint.wardSum
