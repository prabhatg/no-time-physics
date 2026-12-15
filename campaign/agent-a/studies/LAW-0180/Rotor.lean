import Std
namespace Rotor
-- Any sequence of generators commuting with a loop observable commutes with it.
def Fixes {α : Type} (U W : α → α) := ∀ s, W (U s) = U (W s)
def sequence {α : Type} (l : List (α → α)) (s : α) := l.foldl (fun x f => f x) s
theorem compose {α : Type} (U V W : α → α) (hu : Fixes U W) (hv : Fixes V W) :
    Fixes (V ∘ U) W := by
  intro x
  simp only [Function.comp_apply, hu x, hv (U x)]
theorem circuit {α : Type} (W : α → α) (l : List (α → α))
    (h : ∀ U ∈ l, Fixes U W) : Fixes (sequence l) W := by
  induction l with
  | nil => intro x; rfl
  | cons u l ih =>
    have a : Fixes u W := h u (by simp)
    have b : Fixes (sequence l) W := ih (fun f hf => h f (by simp [hf]))
    exact compose u (sequence l) W a b

-- Commutant of a bilateral shift among diagonal integer labels
theorem diagonal (f : Int → Int) (h : ∀ n, f (n+1) = f n) (n : Int) : f n = f 0 := by
  have pos : ∀ k : Nat, f k = f 0 := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih => exact (h k).trans ih
  have neg : ∀ k : Nat, f (- (k : Int)) = f 0 := by
    intro k
    induction k with
    | zero => rfl
    | succ k ih =>
      rw [← h (-((k+1 : Nat) : Int)), show -((k+1 : Nat) : Int)+1 = -(k:Int) by omega]
      exact ih
  cases n with
  | ofNat k => exact pos k
  | negSucc k => exact neg (k+1)
theorem gauss (a b e : Int) :
    (a-1)-(e-1)=a-e ∧ (b+1)+(e-1)=b+e := by omega
theorem edge (M : Int) : -M-1 < -M ∧ M+1 > M := by omega
theorem v2 (m d : Int) : (m+d)*(m+d)-m*m=2*m*d+d*d := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_comm d m, Int.mul_assoc]
  omega
theorem oppositeDrift (k i j : Int) :
    (k+j)*(i) - (i+j)*k = j*(i-k) := by
  simp only [Int.add_mul, Int.mul_sub, Int.mul_comm i k]
  omega
theorem twoScale (x a b : Int) :
    4*(x+a+b)-(x+4*a+16*b)=3*x-12*b := by omega
theorem mass (m : Int) (h : 0 < m) : 1+m > 1 := by omega
#print axioms compose
#print axioms circuit
#print axioms diagonal
#print axioms gauss
#print axioms edge
#print axioms v2
#print axioms oppositeDrift
#print axioms twoScale
#print axioms mass
end Rotor
