import Std
namespace Images
-- Numerators in units 1/(12 L), L positive.
def p (L r : Int) := L*L - 6*(r*(L-r))
def g (L r : Int) := p L r - 1
def h (L n : Int) := n*((L-n)*(L-n-n+3))
macro "poly" : tactic => `(tactic| (
  simp only [g,p,h,Int.sub_mul,Int.mul_sub,Int.add_mul,Int.mul_add,
    Int.zero_mul,Int.mul_zero,Int.one_mul,Int.mul_one]
  <;> try omega))
theorem periodic (L : Int) : g L L = g L 0 := by poly
theorem reflected (L r : Int) : p L (L-r) = p L r := by poly; rw [Int.mul_comm L r]; omega
theorem curvature (L r b : Int) :
    p L (r+b) + p L (r-b) - 2*p L r = 12*(b*b) := by poly
theorem seam (L b : Int) :
    2*p L 0 - p L b - p L (L-b) = 12*(b*(L-b)) := by poly; rw [Int.mul_comm L b]; omega
theorem source (L : Int) :
    2*g L 0 - g L 1 - g L (L-1) = 12*(L-1) := by poly
theorem background (L r : Int) :
    2*g L r - g L (r+1) - g L (r-1) = -12 := by poly
theorem image (L r : Int) :
    g L 0 - g L r - 6*(r*L) = -6*(r*r) := by poly
theorem anti (L n : Int) : h L (n+1) = h L n + g L n := by poly; rw [Int.mul_comm L n]; omega

theorem sumApp (s t : List Int) : (s++t).sum = s.sum + t.sum := by
  induction s with
  | nil => simp
  | cons a s ih => simp [ih,Int.add_assoc]

theorem partialMean (L : Int) (n : Nat) :
    ((List.range n).map fun (i : Nat) => g L i).sum = h L n := by
  induction n with
  | zero => simp [h]
  | succ n ih =>
    rw [List.range_succ,List.map_append,sumApp,ih]
    simp [anti]

theorem zeroMean (L : Nat) :
    ((List.range L).map fun (i : Nat) => g L i).sum = 0 := by
  rw [partialMean]
  simp [h]

-- A finite position distribution. Weights need not sum to 1 here.
def moment (s : List (Nat × Nat)) : Nat :=
  (s.map fun (w,r) => w*(r*r)).sum

theorem correction (L : Int) (s : List (Nat × Nat)) :
    (s.map fun (w,r) => (w:Int)*(g L 0 - g L r - 6*((r:Int)*L))).sum =
      -6*(moment s : Int) := by
  induction s with
  | nil => simp [moment]
  | cons v s ih =>
    rcases v with ⟨w,r⟩
    rw [List.map_cons,List.sum_cons,ih]
    simp only [image,moment,List.map_cons,List.sum_cons,Int.natCast_add,Int.natCast_mul,Int.mul_add]
    rw [Int.mul_left_comm (w:Int)]

theorem signedCorrection (s : List (Nat × Nat)) : -6*(moment s : Int) ≤ 0 := by omega
theorem moving (s t : List (Nat × Nat)) (contracted : 2*moment t = moment s) :
    -6*(moment s : Int) ≤ -6*(moment t : Int) ∧
    -6*(moment s : Int) = 2 * (-6*(moment t : Int)) := by omega

-- Exact continuum primitive difference with homogeneous integer inputs.
def primitive (L n : Int) := n*((L-n)*(L-n-n))
theorem vanishing (L : Int) : primitive L L = primitive L 0 := by simp [primitive]
theorem primitiveStep (L n b : Int) :
    primitive L (n+b) - primitive L n =
      b*p L n + 3*(b*b*(n+n-L)) + (b*b*b+b*b*b) := by
  have six : (6:Int) = 1+1+1+1+1+1 := rfl
  have three : (3:Int) = 1+1+1 := rfl
  simp only [primitive,p,six,three,Int.one_mul,Int.mul_one,Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- At the cubic origin all six neighbors agree. Here u=6 V ΔG∞,
-- v=6 V ΔGbox, V=L^3. The zero-transverse loss is 3/(6V).
theorem cubicLink (V u v : Int) (inf : u=V) (box : v=V-1) :
    3*(u-v)=3 := by omega

#print axioms primitiveStep
#print axioms cubicLink
#print axioms zeroMean
#print axioms source
#print axioms background
#print axioms curvature
#print axioms seam
#print axioms correction
#print axioms signedCorrection
#print axioms moving
end Images
