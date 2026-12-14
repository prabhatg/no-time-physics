import Std
namespace Work

theorem intFlux (x : Int) : x ≤ x*x := by
  by_cases h : x>0
  · have a := Int.mul_le_mul_of_nonneg_left (show 1≤x by omega) (show 0≤x by omega)
    rwa [Int.mul_one] at a
  · have a := Int.mul_nonneg (show 0≤ -x by omega) (show 0≤ -x by omega)
    rw [Int.neg_mul,Int.mul_neg,Int.neg_neg] at a; omega

theorem layer (l : List Int) : l.sum ≤ (l.map fun x => x*x).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons,List.sum_cons];exact Int.add_le_add (intFlux a) ih

theorem layers (l : List (List Int)) (h : ∀ s ∈ l, s.sum=2) :
    2*(l.length:Int) ≤ (l.map fun s => (s.map fun x => x*x).sum).sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have e := h a (by simp)
    have y := layer a
    have z := ih (fun s hs => h s (by simp [hs]))
    simp only [List.map_cons,List.sum_cons,List.length_cons,Int.natCast_add,Int.natCast_one]
    omega

theorem line (l : List Int) (h : ∀ x ∈ l, x=2 ∨ x= -2) :
    (l.map fun x => x*x).sum = 4*(l.length:Int) := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have v := ih (fun x hx => h x (by simp [hx]))
    rcases h a (by simp) with e|e <;> simp [e,v] <;> omega

theorem secondDifference (k n : Int) :
    k*((n+2)*(n+2))-2*(k*((n+1)*(n+1)))+k*(n*n)=2*k := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.one_mul,Int.mul_one]
  rw [Int.mul_comm n 2, Int.mul_left_comm k 2]
  omega

theorem uniqueQuadratic (f : Nat → Int) (k : Int) (zero : f 0=0) (unit : f 1=k)
    (rule : ∀ n, f (n+2)-2*f (n+1)+f n=2*k) (n : Nat) :
    f n=k*((n:Int)*n) ∧ f (n+1)=k*(((n:Int)+1)*(n+1)) := by
  induction n with
  | zero => simp [zero,unit]
  | succ n ih =>
    have a := rule n
    have b := secondDifference k n
    simp only [Int.natCast_succ]
    rw [show (n:Int)+1+1=n+2 by omega]
    refine ⟨ih.2, ?_⟩
    change f (n+2)=_
    omega

theorem twoUnits (a b : Int) (response : b-2*a=2*a) : b=4*a := by omega
theorem threshold0 (x m : Int) (c : 3*x≤2*m) (p : 0≤m) :
    4*x≤x+2*m ∧ 4*x≤4*m := by omega
theorem threshold1 (x m : Int) (c : 2*m≤3*x) (d : x≤2*m) :
    x+2*m≤4*x ∧ x+2*m≤4*m := by omega
theorem threshold2 (x m : Int) (d : 2*m≤x) (p : 0≤m) :
    4*m≤4*x ∧ 4*m≤x+2*m := by omega

theorem bound (x y t : Int) (a : 0≤x) (b : x≤y) (c : y≤3*t) :
    x*x≤9*(t*t) := by
  have j := Int.mul_le_mul_of_nonneg_right (show x≤3*t by omega) a
  have k := Int.mul_le_mul_of_nonneg_left (show x≤3*t by omega) (show 0≤3*t by omega)
  rw [Int.mul_assoc 3 t (3*t), Int.mul_left_comm t 3] at k
  omega

theorem score (a b r : Int) (h : a>b) (t : r>0) : a*r>b*r :=
  Int.mul_lt_mul_of_pos_right h t

theorem denominator (n issued missing wrong right : Nat) (h : n=issued+missing)
    (g : issued=wrong+right) : wrong+right+missing=n := by omega
end Work
#print axioms Work.intFlux
#print axioms Work.layer
#print axioms Work.layers
#print axioms Work.line
#print axioms Work.secondDifference
#print axioms Work.uniqueQuadratic
#print axioms Work.twoUnits
#print axioms Work.threshold0
#print axioms Work.threshold1
#print axioms Work.threshold2
#print axioms Work.bound
#print axioms Work.score
#print axioms Work.denominator
