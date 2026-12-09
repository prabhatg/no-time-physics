import Std

namespace ClockOffsets

/-- w records the accumulated difference of two rest-normalized clocks, in signed bins.
    The scheduler may choose any directed edge permitted by Step. -/
inductive Reach {V : Type} (Step : V → V → Prop) (increment : V → V → Int) (s : V) :
    V → Int → Prop where
  | start : Reach Step increment s s 0
  | append {u v : V} {w : Int} (p : Reach Step increment s u w) (edge : Step u v) :
    Reach Step increment s v (w + increment u v)

/-- For physically reachable states, one endpoint correction can reconcile both clocks on
    every history iff every local increment is its endpoint difference. There is no metric
    or global scheduler in the statement. Reachability and the reported increment are inputs. -/
theorem endpoint_calibration_iff {V : Type} (Step : V → V → Prop) (increment : V → V → Int)
    (s : V) (connected : ∀ v, ∃ w, Reach Step increment s v w) :
    (∀ v x y, Reach Step increment s v x → Reach Step increment s v y → x = y) ↔
    (∃ offset : V → Int, ∀ u v, Step u v → increment u v = offset v - offset u) := by
  constructor
  · intro agree
    let f : V → Int := fun v => Classical.choose (connected v)
    have hf : ∀ v, Reach Step increment s v (f v) :=
      fun v => Classical.choose_spec (connected v)
    refine ⟨f, ?_⟩
    intro u v edge
    have h := agree v _ _ (Reach.append (hf u) edge) (hf v)
    omega
  · rintro ⟨f, gradient⟩
    have terminal : ∀ {v w}, Reach Step increment s v w → w = f v - f s := by
      intro v w p
      induction p with
      | start => omega
      | append p edge ih =>
        have h := gradient _ _ edge
        omega
    intro v x y p q
    exact (terminal p).trans (terminal q).symm

/-- A path to the same local state with a nonzero accumulated defect allows no endpoint fix. -/
theorem closed_defect {V : Type} {Step : V → V → Prop} {inc : V → V → Int} {s : V}
    (connected : ∀ v, ∃ w, Reach Step inc s v w) {d : Int}
    (loop : Reach Step inc s s d) (nonzero : d ≠ 0) :
    ¬ ∃ offset : V → Int, ∀ u v, Step u v → inc u v = offset v - offset u := by
  intro h
  exact nonzero ((endpoint_calibration_iff Step inc s connected).mpr h s d 0 loop Reach.start)

end ClockOffsets
