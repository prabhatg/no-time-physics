import Std
namespace Perimeter

-- Common factors at each of two times cancel from the double ratio.
theorem cancel (c d x y z t a b : Int) (p : c>0) (q : d>0)
    (h : (c*x)*(d*y)*a = (c*z)*(d*t)*b) : x*y*a = z*t*b := by
  have i : c*d*(x*y*a) = c*d*(z*t*b) := by
    simpa only [Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] using h
  exact Int.eq_of_mul_eq_mul_left (by have := Int.mul_pos p q; omega) i

-- A complete square leaves the cross term even after the spectator is removed.
theorem cross (x y : Int) : (x-y)*(x-y)-y*y=x*x-2*(x*y) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm]
  omega

-- Lower bound for the energy of an integer unit distribution.
theorem abs_le_square (x : Int) : x ≤ x*x ∧ -x ≤ x*x := by
  by_cases a : x=0
  · simp [a]
  by_cases b : x>0
  · have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ x by omega) (show x≥0 by omega)
    rw [Int.mul_one] at h
    omega
  have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ -x by omega) (show -x≥0 by omega)
  rw [Int.mul_one, Int.neg_mul_neg] at h
  omega

theorem net (l : List Int) : l.sum ≤ (l.map (fun x => x*x)).sum := by
  induction l with
  | nil => simp
  | cons h t ih =>
    simp only [List.sum_cons,List.map_cons]
    have := (abs_le_square h).1
    omega

-- Small square norm with net one implies a single site or two plus, one minus.
theorem bigEntry (j tail : Int) (p : j≥2 ∨ j≤ -2) (u : tail≥1-j)
    (v : tail≥j-1) : j*j+tail≥5 := by
  have h : (j-2)*(j-2)≥0 := by have := abs_le_square (j-2); omega
  have k : (j+2)*(j+2)≥0 := by have := abs_le_square (j+2); omega
  simp only [Int.sub_mul,Int.mul_sub,Int.add_mul,Int.mul_add,Int.mul_comm] at h k
  omega

theorem small (pos neg other : Nat) (a : pos=neg+1) (b : pos+neg+4*other<5) :
    other=0 ∧ ((pos=1 ∧ neg=0) ∨ (pos=2 ∧ neg=1)) := by omega

theorem three (g h p q s : Int) (m : 2*h < g) (a : p≤h) (b : q≤h) (c : s≥0) :
    3*g + 2*(s-p-q)>g := by omega

theorem large (n g scale : Int) (k : n≥5) (q : g<5*scale) (p : scale≥0) :
    g<n*scale := by
  have := Int.mul_le_mul_of_nonneg_right k p
  omega

-- Sum of four squared terms controls the curl.
theorem circulation (a b c d : Int) :
    4*(a*a+b*b+c*c+d*d) - (a+b+c+d)*(a+b+c+d) =
    (a-b)*(a-b)+(a-c)*(a-c)+(a-d)*(a-d)+(b-c)*(b-c)+(b-d)*(b-d)+(c-d)*(c-d) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_add, Int.add_mul,Int.mul_comm]
  omega

theorem curl (x unit : Int) (_p : unit>0) :
    x ≤ -2*unit ∨ x+4*unit ≥ 2*unit := by omega

theorem levels (i j a b : Nat) (u : i<j) (v : a≤4*i+1) (w : 4*j≤b) :
    a < b := by omega

theorem penalty (a b free cost : Int) (p : a ≤ free) (q : b ≤ free)
    (k : a ≤ cost ∨ b ≤ cost) : a+b ≤ free+cost := by omega

-- Counts in unnormalised units, spatial orthogonal turn swaps.
theorem turn (total free cost : Int) :
    (total-24)*free+12*(free+cost)=total*free-12*(free-cost) := by
  rw [Int.sub_mul,Int.mul_add]
  omega

-- Integer flux plus a Coulomb boundary field, in common units.
theorem extra (j u b : Int) (p : 0<u) (q : 6*b≥ -u) (r : 6*b≤u) :
    3*(u*(j*j) + 2*(b*j)) ≥ 2*(u*(j*j)) := by
  have h := abs_le_square j
  have k := Int.mul_le_mul_of_nonneg_left h.1 (show u≥0 by omega)
  have l := Int.mul_le_mul_of_nonneg_left h.2 (show u≥0 by omega)
  rw [Int.mul_neg] at l
  by_cases s : j≥0
  · have v := Int.mul_le_mul_of_nonneg_right q s
    rw [Int.neg_mul,Int.mul_assoc] at v
    omega
  have v := Int.mul_le_mul_of_nonneg_right r (show -j≥0 by omega)
  rw [Int.mul_neg,Int.mul_neg,Int.mul_assoc] at v
  omega

#print axioms cancel
#print axioms net
#print axioms circulation
#print axioms extra
end Perimeter
