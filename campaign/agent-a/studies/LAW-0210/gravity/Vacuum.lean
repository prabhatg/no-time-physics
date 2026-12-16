import Std
namespace Vacuum
-- x is signed change to stress or soft charge, y signed response.
-- 0<=kernel<=1 implies y lies between 0 and x.
def allowed (r : Int × Int) : Prop :=
  (0 ≤ r.2 ∧ r.2 ≤ r.1) ∨ (r.1 ≤ r.2 ∧ r.2 ≤ 0)
def signed (s : List (Int × Int)) := (s.map Prod.fst).sum
def reading (s : List (Int × Int)) := (s.map Prod.snd).sum
def budget (s : List (Int × Int)) := (s.map (fun r => r.1.natAbs)).sum

theorem centered (s : List (Int × Int)) (h : ∀ r ∈ s, allowed r) :
  (2*reading s - signed s).natAbs ≤ budget s := by
  induction s with
  | nil => simp [reading,signed,budget]
  | cons r s ih =>
    have hr := h r (by simp)
    have hf := ih (fun t ht => h t (by simp [ht]))
    unfold allowed at hr
    simp only [reading,signed,budget,List.map_cons,List.sum_cons] at *
    omega
theorem uniform (s : List (Int × Int)) (h : ∀ r ∈ s, allowed r)
    (z : signed s=0) : 2*(reading s).natAbs ≤ budget s := by
  have e := centered s h
  omega

-- Given one indistinguishable finite-rate witness per scale, no
-- real-valued upper surrogate with finite integer ceiling can succeed.
theorem noPredictor {Model Data : Type} (pin : Model → Data)
    (base : Model) (rho : Model → Nat) (rival : Nat → Model)
    (D : Nat) (same : ∀ n, D ≤ n → pin (rival n)=pin base)
    (gain : ∀ n, D ≤ n → n ≤ rho (rival n)+D) :
    ∀ f : Data → Nat, ∃ m : Model, pin m=pin base ∧ f (pin m) < rho m := by
  intro f
  let n := f (pin base)+D+1
  have hn : D ≤ n := by unfold n; omega
  have p := same n hn
  have g := gain n hn
  refine ⟨rival n,p,?_⟩
  rw [p]
  unfold n at g ⊢
  omega

theorem blocked (x r y cap : Nat) (h : r ≤ cap*x) (k : x ≤ y) :
    r ≤ cap*y := Nat.le_trans h (Nat.mul_le_mul_left cap k)
#print axioms centered
#print axioms uniform
#print axioms noPredictor
#print axioms blocked
end Vacuum
