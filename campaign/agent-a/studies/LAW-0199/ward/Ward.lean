import Std

namespace Bulk

-- Local products along a covariant shift. Adjacent phase factors telescope.
theorem telescope (xs : List Int) (p q : Int) :
    (xs.foldl (fun z u => (z.1+u-z.2,u)) (0,p) |>
      fun z => z.1+q-z.2) = q-p := by
  have aux : ∀ (ys : List Int) (a b : Int),
      (ys.foldl (fun z u => (z.1+u-z.2,u)) (a,b) |>
      fun z => z.1+q-z.2) = a+q-b := by
    intro ys
    induction ys with
    | nil => intros; rfl
    | cons y l ih =>
      intro a b
      simp only [List.foldl_cons]
      have h := ih (a+y-b) y
      simp only at h
      omega
  rw [aux]
  omega

-- Cyclic rotation reduces the real part of the square of a commutator
-- to twice the trace loss. R stands for matrices.
theorem dyadicGap {R S : Type} [Mul R] [Sub R] [Sub S]
    (assoc : ∀ x y z : R, x*y*z=x*(y*z))
    (tr : R → S) (cyc : ∀ x y : R, tr (x*y)=tr (y*x))
    (lin : ∀ x y z : R, tr ((x-y)*z)=tr (x*z)-tr (y*z))
    (a b : R) :
    tr ((b*a-a*b)*(a*b-b*a)) =
      (tr ((a*a)*(b*b)) - tr ((a*b)*(a*b))) -
       (tr ((a*b)*(a*b)) - tr ((a*a)*(b*b))) := by
  have cross : tr ((b*a)*(a*b))=tr ((a*a)*(b*b)) := by
    rw [assoc,cyc]
    simp only [assoc]
  have c2 : tr ((a*b)*(b*a))=tr ((a*a)*(b*b)) := by
    rw [cyc (a*b) (b*a),cross]
  have c3 : tr ((b*a)*(b*a))=tr ((a*b)*(a*b)) := by
    rw [assoc,cyc]
    simp only [assoc]
  rw [lin,cyc (b*a),lin,cyc (a*b) (a*b-b*a),lin,cross,c2,c3]

-- Sum of componentwise positive lower certificates in common scaled units.
theorem sumFloor {I : Type} (is : List I) (a b : I → Nat) (k : Nat)
    (each : ∀ i, k*b i ≤ a i) :
    k*(is.map b).sum ≤ (is.map a).sum := by
  induction is with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    exact Nat.add_le_add (each x) ih

-- Average over the three choices of the last two axes.
theorem three (Z X Y W k : Nat)
    (a : k*X ≤ Z) (b : k*Y ≤ Z) (c : k*W ≤ Z) :
    k*(X+Y+W) ≤ 3*Z := by
  rw [Nat.mul_add,Nat.mul_add]
  omega

-- Charge torque net of the two edge ends vanishes.
theorem endBalance (left right flux : Int) :
    (left+flux)+(right-flux)=left+right := by omega

-- Improvement term from a symmetric graph Laplacian has zero integral.
theorem improve (x y c : Int) :
    (x+c*(x-y))+(y+c*(y-x))=x+y := by
  simp only [Int.mul_sub]
  omega

#print axioms telescope
#print axioms dyadicGap
#print axioms sumFloor
#print axioms three
#print axioms endBalance
#print axioms improve
end Bulk
