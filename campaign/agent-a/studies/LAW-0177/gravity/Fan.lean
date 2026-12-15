import Std

namespace Fan
-- U(1) direct flux plus all middle fluxes.
def crossing (l : List Int) := (-l.sum) :: l
theorem neutral (l : List Int) : (crossing l).sum = 0 := by
  simp [crossing]; omega
theorem injective (a b : List Int) (h : crossing a = crossing b) : a=b := by
  exact (List.cons.inj h).2
theorem directPerm (a b : List Int) (h : a.Perm b) :
    -a.sum = -b.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [List.sum_cons]; omega
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ ih jh => exact ih.trans jh

-- Apply the star Laplacian to center c and leaf values.
def star (c : Int) (a : List Int) :=
  ((a.length : Int)*c-a.sum, a.map (fun x => x-c))
theorem leafModes (a : List Int) (h : a.sum=0) : star 0 a = (0,a) := by
  simp [star,h]
theorem radial (m : Nat) : star (-(m : Int)) (List.replicate m (1:Int)) =
    (((m:Int)+1)*(-(m:Int)), List.replicate m ((m:Int)+1)) := by
  have hs : (List.replicate m (1:Int)).sum = (m:Int) := by
    induction m with
    | zero => rfl
    | succ k ih => rw [List.replicate_succ, List.sum_cons, ih]; omega
  simp only [star,List.length_replicate,hs,List.map_replicate]
  rw [Int.add_mul,Int.one_mul,Int.mul_neg,Int.sub_eq_add_neg]
  have e : 1 - -(m:Int) = (m:Int)+1 := by omega
  rw [e]

end Fan
