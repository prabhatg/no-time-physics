import Std
namespace Pole
-- Rational real and imaginary components after clearing common denominators.
theorem finiteWard (s r c h x y : Int)
    (hs : s*c+h=x) (hr : r*c+h=y) :
    (s-r)*c=x-y := by rw [Int.sub_mul]; omega

theorem unique (s r a b h j x y : Int) (ne : s ≠ r)
    (hs : s*a+h=x) (hr : r*a+h=y)
    (us : s*b+j=x) (ur : r*b+j=y) : a=b ∧ h=j := by
  have A := finiteWard s r a h x y hs hr
  have B := finiteWard s r b j x y us ur
  have m : (s-r)*(a-b)=0 := by rw [Int.mul_sub,A,B]; omega
  rcases Int.mul_eq_zero.mp m with h1|h1
  · omega
  · have hab : a=b := by omega
    subst b
    exact ⟨rfl,by omega⟩

theorem poleContact (s a h : Int) (hp : s*a+h=0) : h= -(s*a) := by omega

-- Treat the two real components independently. The omitted self-energy
-- need not be real.
theorem omission (a b x y : Int) (ne : a ≠ 0 ∨ b ≠ 0) :
    (x+a,y+b) ≠ (x,y) := by
  intro he
  simp at he
  omega

theorem boost (e g m w p : Int) (hi : e*g=m*w)
    (hr : 4*e*e-g*g=4*p*p+4*m*m-w*w) :
    4*e*e-g*g-4*p*p=4*m*m-w*w ∧ m*w=e*g := by omega

theorem calibrated (z s t a : Int) (eq : s=t) :
    a+z*(s-t)=a := by rw [eq]; simp

theorem threshold (x d k goal : Nat)
    (h : goal*d < x) (q : x ≤ goal*(d+k)) : k > 0 := by
  rw [Nat.mul_add] at q
  by_cases e : k = 0
  · subst k; simp at q; omega
  · omega

-- Sum of cut contributions has positive imaginary sign above the real axis.
theorem passive (l : List Int) (h : ∀ x ∈ l, 0 ≤ x) : 0 ≤ l.sum := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have m := h a (by simp)
    have n := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    rw [List.sum_cons]
    omega
#print axioms finiteWard
#print axioms unique
#print axioms poleContact
#print axioms omission
#print axioms boost
#print axioms calibrated
#print axioms threshold
#print axioms passive
end Pole
