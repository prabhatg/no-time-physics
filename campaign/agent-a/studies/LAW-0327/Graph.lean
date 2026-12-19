import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Graph

abbrev State := ℝ × ℝ
structure Cell where
  k : ℝ
  h : ℝ
  hk : 0 ≤ k
  hh : 0 < h

-- Current jump then potential drop, h is resistance.
noncomputable def step (c : Cell) (p : State) : State :=
  (p.1+c.h*(p.2+c.k*p.1),p.2+c.k*p.1)
noncomputable def run (cs : List Cell) (p : State) := cs.foldl (fun z c => step c z) p
noncomputable def scale (x : ℝ) (p : State) : State := (x*p.1,x*p.2)

theorem nonneg (cs : List Cell) (p : State) (a : 0<p.1) (b : 0≤p.2) :
    0<(run cs p).1 ∧ 0≤(run cs p).2 := by
  induction cs generalizing p with
  | nil => exact ⟨a,b⟩
  | cons c t ih =>
    apply ih (step c p)
    · exact add_pos_of_pos_of_nonneg a (mul_nonneg c.hh.le
        (add_nonneg b (mul_nonneg c.hk a.le)))
    · exact add_nonneg b (mul_nonneg c.hk a.le)

theorem linear (cs : List Cell) (x : ℝ) (p : State) :
    run cs (scale x p) = scale x (run cs p) := by
  induction cs generalizing p with
  | nil => rfl
  | cons c t ih =>
    have e : step c (scale x p) = scale x (step c p) := by
      unfold step scale;apply Prod.ext <;> simp only <;> ring
    change run t (step c (scale x p))=scale x (run t (step c p))
    rw [e,ih]

theorem shoot (cs : List Cell) (x : ℝ) :
    (run cs (x,0)).1=x*(run cs (1,0)).1 := by
  have h := linear cs x (1,0)
  simp only [scale,mul_one,mul_zero] at h
  exact congrArg Prod.fst h

theorem unique (cs : List Cell) (b : ℝ) (hb : 0<b) :
    ∃! x : ℝ, 0<x ∧ (run cs (x,0)).1=b := by
  have h := (nonneg cs (1,0) (by norm_num) (by norm_num)).1
  refine ⟨b/(run cs (1,0)).1, ⟨div_pos hb h, ?_⟩, ?_⟩
  · rw [shoot, div_mul_cancel₀ b (ne_of_gt h)]
  · intro y hy
    apply (eq_div_iff (ne_of_gt h)).mpr
    rw [←shoot];exact hy.2

theorem stepEnergy (c : Cell) (p : State) :
    (step c p).1*(step c p).2-p.1*p.2 =
    c.k*p.1^2+c.h*(step c p).2^2 := by unfold step;simp only;ring

theorem positiveForm (c : Cell) (p : State) :
    0 ≤ (step c p).1*(step c p).2-p.1*p.2 := by
  rw [stepEnergy]
  exact add_nonneg (mul_nonneg c.hk (sq_nonneg _)) (mul_nonneg c.hh.le (sq_nonneg _))

noncomputable def outside (b q : ℝ) (ls : List ℝ) := b-q*ls.sum
theorem exterior (b q : ℝ) (ls : List ℝ) (x y : ℝ)
    (a : x+q*ls.sum=b) (d : y+q*ls.sum=b) : x=y := by linarith
theorem propagate (x q : ℝ) (ls : List ℝ) :
    ls.foldl (fun y h => y+h*q) x = x+q*ls.sum := by
  induction ls generalizing x with
  | nil => simp
  | cons h t ih => rw [List.foldl_cons,ih,List.sum_cons];ring

theorem virial (f : ℕ → ℝ) (n : ℕ) (A : ℕ → ℝ)
    (h : ∀ i<n, A (i+1)=A i+f (i+1)-f i) :
    A n-A 0=f n-f 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    linarith [h n (Nat.lt_succ_self n)]

theorem swap (a b x y : ℝ) (hb : b≠0) (hx : x≠0) (hy : y≠0) :
    (a*x)*(a*y)/((b*y)*(b*x))=(a/b)^2 := by field_simp;ring
end Graph
#print axioms Graph.nonneg
#print axioms Graph.linear
#print axioms Graph.shoot
#print axioms Graph.unique
#print axioms Graph.stepEnergy
#print axioms Graph.positiveForm
#print axioms Graph.exterior
#print axioms Graph.propagate
#print axioms Graph.virial
#print axioms Graph.swap
