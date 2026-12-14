import Std
namespace Response

-- Polynomial division before the dispersion integral, with denominators cleared.
theorem divide (a b c d z : Int) :
    a*z*z+b*z+c = a*d*d+b*d+c - (a*(d+z)+b)*(d-z) := by
  simp only [Int.mul_sub,Int.mul_add,Int.add_mul,Int.mul_assoc,Int.mul_comm z d]
  omega

theorem twoMoments (d z : Int) :
    d*d*d=(d*d+z*d)*(d-z)+z*z*d := by
  simp only [Int.mul_sub,Int.add_mul,Int.mul_assoc,Int.mul_comm z d,Int.mul_left_comm d z]
  omega

theorem interference (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*(x*y) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_add,Int.add_mul,Int.mul_comm y x]
  omega

-- If a polynomial a+bz is fixed at two distinct points, it is fixed everywhere.
theorem unique (a b c d x y : Int) (xy : x ≠ y)
    (h : a+b*x=c+d*x) (g : a+b*y=c+d*y) : a=c ∧ b=d := by
  have e : (b-d)*(x-y)=0 := by
    rw [Int.sub_mul,Int.mul_sub,Int.mul_sub]
    omega
  rcases Int.mul_eq_zero.mp e with l|r
  · have eq : b=d := by omega
    subst b
    exact ⟨by omega,rfl⟩
  · omega

-- p=25 Lambda^2 in units of 1/s, weight common to the two cleared readings.
structure Pole where
  p : Int
  s : Int
  w : Int
  pos : 0 < s
  gap : 36*s ≤ p
  weight : 0 ≤ w

def first (r : Pole) := 16*(r.p-9*r.s)*r.w
def second (r : Pole) := 81*(r.p-4*r.s)*r.w
theorem poleBound (r : Pole) :
    81 * first r ≤ 16 * second r ∧ second r ≤ 6 * first r := by
  have a := Int.mul_nonneg (Int.le_of_lt r.pos) r.weight
  have b := Int.mul_le_mul_of_nonneg_right r.gap r.weight
  unfold first second
  simp only [Int.mul_assoc, Int.sub_mul] at b ⊢
  omega

theorem mixture (rs : List Pole) :
    81 * (rs.map first).sum ≤ 16 * (rs.map second).sum ∧
    (rs.map second).sum ≤ 6 * (rs.map first).sum := by
  induction rs with
  | nil => decide
  | cons r rs ih =>
    have h := poleBound r
    simp only [List.map_cons,List.sum_cons]
    omega

def echo (T : Int) (xs : List (Int × Int)) :=
  (xs.map fun x => if x.1 < T then x.2 else 0).sum
theorem front (T L : Int) (xs : List (Int × Int))
    (h : ∀ x ∈ xs, L ≤ x.1) (early : T ≤ L) : echo T xs=0 := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    have e : ¬ a.1 < T := Int.not_lt.mpr (Int.le_trans early (h a (by simp)))
    have z := ih (fun x hx => h x (by simp [hx]))
    unfold echo at z ⊢
    simp only [List.map_cons,List.sum_cons,if_neg e, z,Int.zero_add]

theorem crossEnergy (u v x y : Int) :
    (u+v)*(y-x)+(x+y)*(v-u)=2*(v*y-u*x) := by
  simp only [Int.mul_sub,Int.add_mul,Int.mul_comm x v,Int.mul_comm x u,
    Int.mul_comm y u,Int.mul_comm y v]
  omega

theorem oddBlock (a b t s : Int) :
    ((1-a)*(1-b)-(2*t*s)*(2*t*s)<0) ↔
    (1-a)*(1-b)<4*(t*t*(s*s)) := by
  simp only [Int.mul_assoc,Int.mul_left_comm t 2,Int.mul_left_comm s 2,Int.mul_left_comm s t]
  omega

#print axioms divide
#print axioms twoMoments
#print axioms interference
#print axioms unique
#print axioms poleBound
#print axioms mixture
#print axioms front
#print axioms crossEnergy
#print axioms oddBlock
end Response
