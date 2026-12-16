import Std
namespace Moments

-- Any nonnegative measure gives monotone moments against 0 <= 1/u <= 1.
-- The resulting sum rules are expressed in a common real unit,
-- or as endpoint inequalities in integer ticks.
theorem resolved (m e c x : Int) (h : c = 3*m) (k : x=e) (pos : e>0) :
    (3*m-c)-(3*e-x)<0 := by omega

theorem scalar (a b c d e f : Int)
    (h : b=a) (i : c=b) (j : 5*e=3*d) (k : 7*f=5*e) (l : d>0) :
    (a-2*b+c)-(d-2*e+f)<0 := by omega

-- Two scalar flavors plus one Dirac. Separate scalar and fermion measures
-- are allowed. Equality of the form factors equates the first inverse moments.
theorem separation (a b s f : Int)
    (h : s=a) (i : f=b) (j : s+3*b-f=3*a) : a=b := by omega

-- A finite weighted observation cannot be negative on a positive spectrum.
theorem spectrum (l : List (Int × Int)) (p : ∀ x ∈ l, 0 ≤ x.1 ∧ 0 ≤ x.2) :
    0 ≤ (l.map (fun x => x.1*x.2)).sum := by
  induction l with
  | nil => simp
  | cons a t ih =>
    have b := p a (by simp)
    have c := ih (fun x h => p x (by simp [h]))
    have d := Int.mul_nonneg b.1 b.2
    simp only [List.map_cons,List.sum_cons]
    omega

theorem positiveDeficit (p n e : Int) (a : p≥0) (b : p-n= -2*e) : n ≥ 2*e := by omega

-- Mellin transform of the two successive averages at integer inverse moments.
theorem scale (j : Int) :
    (2*j+1)*(2*j+3)-6*(2*j+3)+15=4*j*(j-1) := by
  simp only [Int.add_mul, Int.mul_add, Int.mul_sub, Int.mul_one, Int.one_mul, Int.mul_assoc]
  rw [show j*(2*j) = 2*(j*j) by rw [← Int.mul_assoc,Int.mul_comm j 2,Int.mul_assoc]]
  omega

-- If two regulators produce exactly the same shape, the ODE for the
-- difference in the third velocity moment has zero derivative.
theorem difference (u d x y : Int)
    (h : 2*u*d=3*(x-y)) (b : y=3*x) : u*d = -y := by
  have e : 2*u*d=2*(u*d) := Int.mul_assoc _ _ _
  omega

-- Positive recurrence implies a rising threshold ratio cannot re-cross down.
theorem once (x y z : Int) (h : x<0) (k : y≤x) (i : z≤y) : z<0 := by omega
#print axioms resolved
#print axioms scalar
#print axioms spectrum
#print axioms scale
#print axioms difference
end Moments
