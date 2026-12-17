import Std
namespace Screen
theorem ward (p r a h x y : Int) (l : p*a+h=x) (k : r*a+h=y) :
    (p-r)*a=x-y := by rw [Int.sub_mul]; omega
theorem positiveSum (a : List Int) (h : ∀ x ∈ a, x ≥ 0) : a.sum ≥ 0 := by
  induction a with
  | nil => simp
  | cons x xs ih =>
    have e := h x (by simp)
    have f := ih (fun y hy => h y (by simp [hy]))
    rw [List.sum_cons];omega
theorem saturation (budget bare continuum : Nat)
    (h : bare+continuum=budget) (g : continuum=budget) : bare=0 := by omega
theorem dropContact (d r c a b : Int) (s : d=c+a) (t : r=c+b) :
    d-r=a-b := by omega
theorem tail (a b d y : Nat) (p : a+b=d) (s : y ≤ a) :
    d-y = b+(a-y) := by omega
theorem dominate (cap x y z : Nat) (h : x ≤ cap) (k : y ≤ z) :
    x*y ≤ cap*z := Nat.mul_le_mul h k
theorem omitted (s a b c : Nat) (hs : s=a+b) (q : a≤c) :
    s≤c+b := by omega
theorem measured (d c w : Nat) (h : c+w=d) (pos : 0<c) : w<d := by omega
#print axioms ward
#print axioms positiveSum
#print axioms saturation
#print axioms dropContact
#print axioms tail
#print axioms dominate
#print axioms omitted
#print axioms measured
end Screen
