import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Star
-- Ray order ++,+-,-+,-- on a coordinate plane. The four coefficients
-- are the two force components, the common diagonal and the shear.
theorem planeRight (x y d s : ℝ) :
    let a := (x+y+d+s)/4
    let b := (x-y+d-s)/4
    let c := (-x+y+d-s)/4
    let e := (-x-y+d+s)/4
    a+b-c-e=x ∧ a-b+c-e=y ∧ a+b+c+e=d ∧ a-b-c+e=s := by
  dsimp
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem planeLeft (a b c e : ℝ) :
    let x := a+b-c-e
    let y := a-b+c-e
    let d := a+b+c+e
    let s := a-b-c+e
    (x+y+d+s)/4=a ∧ (x-y+d-s)/4=b ∧
    (-x+y+d-s)/4=c ∧ (-x-y+d+s)/4=e := by
  dsimp
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

-- At each of the four axes, three independent plane loads meet.
theorem balanced (a b c : ℝ) : a+b+c=0 ↔ c= -a-b := by
  constructor <;> intro h <;> linarith

-- Pair-diagonal coordinates a,b,c,x,y,z correspond to 12,13,23,14,24,34.
-- For ANY four diagonals and ANY two remaining coordinates there is
-- a unique choice of the other four. Off-diagonals pass through unaltered.
theorem complete (p q r t x y : ℝ) :
    ∃ a b c z : ℝ, (a+b+x=p ∧ a+c+y=q ∧ b+c+z=r ∧ x+y+z=t) ∧
    ∀ u v w k : ℝ, u+v+x=p → u+w+y=q → v+w+k=r → x+y+k=t →
      u=a ∧ v=b ∧ w=c ∧ k=z := by
  refine ⟨(p-x+(q-y)-(r-(t-x-y)))/2, (p-x-(q-y)+(r-(t-x-y)))/2,
    (-(p-x)+(q-y)+(r-(t-x-y)))/2, t-x-y, ?_, ?_⟩
  · exact ⟨by ring, by ring, by ring, by ring⟩
  · intro u v w k h1 h2 h3 h4
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem axes (a b : ℝ) : a-b=0 ↔ a=b := sub_eq_zero

theorem shearIndependent (a b : ℝ) (diag : a - (-a) = 0) (off : b=0) :
    a=0 ∧ b=0 := ⟨by linarith,off⟩

#print axioms planeRight
#print axioms planeLeft
#print axioms balanced
#print axioms complete
#print axioms axes
#print axioms shearIndependent
end Star

namespace Star
-- Four independent triples of plane loads, each with one balance condition.
abbrev Triple := ℝ × ℝ × ℝ
def bal (f : Fin 4 → Triple) : Prop := ∀ i, (f i).1 + (f i).2.1 + (f i).2.2 = 0
def encode (u : Fin 4 → ℝ × ℝ) (i : Fin 4) : Triple :=
  ((u i).1, (u i).2, -(u i).1-(u i).2)
theorem allForces (f : Fin 4 → Triple) : bal f ↔ ∃! u, encode u = f := by
  constructor
  · intro h
    refine ⟨fun i => ((f i).1, (f i).2.1), ?_, ?_⟩
    · funext i
      have p := (balanced _ _ _).mp (h i)
      exact Prod.ext rfl (Prod.ext rfl p.symm)
    · intro v hv
      subst f
      rfl
  · rintro ⟨u,rfl,_⟩ i
    simp only [encode]
    ring

-- Free real coordinates after the bijections above. Four force pairs and
-- six plane diagonals plus six shears. The stress sees four plus six.
theorem coordinateCounts :
    4*2 + 6 + 6 = 20 ∧ 4 + 6 = 10 ∧ 4*2 + 2 = 10 := by decide
#print axioms allForces
#print axioms coordinateCounts
end Star
