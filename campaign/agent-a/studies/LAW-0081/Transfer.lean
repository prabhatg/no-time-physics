import Std
namespace Transfer
-- Integers clear common denominators. Test results below refer to the
-- specified finite labels or algebraic reduced models, not to floating code.
abbrev T := Fin 3
def meet (i j : T) (f : Bool) : T × T × Bool :=
  if i = 1 ∧ j = 1 then (2,2,f)
  else if i = 2 ∧ j = 2 then (1,1,f)
  else (i,j,!f)
def op (x : T × T × Bool) := meet x.1 x.2.1 x.2.2
def energy (x : T × T × Bool) := x.1.val+(2-x.2.1.val)
theorem involution : ∀ x : T × T × Bool, op (op x) = x := by
  rintro ⟨i,j,f⟩
  exact (by decide : ∀ i j : T, ∀ f : Bool, op (op (i,j,f)) = (i,j,f)) i j f
theorem conserved : ∀ x : T × T × Bool, energy (op x) = energy x := by
  rintro ⟨i,j,f⟩
  exact (by decide : ∀ i j : T, ∀ f : Bool, energy (op (i,j,f)) = energy (i,j,f)) i j f
theorem reversible : ∀ x y : T × T × Bool, op x = op y → x = y := by
  intro x y h
  rw [← involution x, ← involution y, h]
theorem forward_load (i j : T) :
  i.val+(2-j.val)+0 = 0+(2-j.val)+i.val := by omega
theorem reverse_load (i j : T) :
  i.val+(2-j.val)+2 = i.val+2+(2-j.val) := by omega
theorem spare_balance (x y a b : Int) (h : x+y=a+b) : a-x= -(b-y) := by omega
theorem arm_commute {α β : Type} (g : α → α) (h : β → β) (p : α × β) :
    Prod.map g id (Prod.map id h p) = Prod.map id h (Prod.map g id p) := rfl
theorem trit_labels : ∀ x : T, (x.val + 3 - x.val)%3=0 := by decide
theorem cancel_flags (p q t : Int) : (p+t)+(q-t)=p+q := by omega
theorem opposite (p t : Int) (h : t ≠ 0) : p+t ≠ p-t := by omega
theorem joint_recover (a b e : Int) (h : a=b+e) : e=a-b := by omega
theorem sharp_midpoint (m r y : Int) (_p : 0<r) :
    m+r-y ≥ r ∨ y-(m-r) ≥ r := by omega
theorem polarizations (u v x y : Int) :
    (u+x)+(u-x)=2*u ∧ (v+y)-(v-y)=2*y := by omega
-- a,b are diagonals. u+iv and x+iy are the two off-diagonal entries.
-- q and t denote twice the calibrated real and imaginary input expectations.
theorem real_part (a b u x q t : Int)
    (hq : q=a+b+u+x) (ht : t=u-x) :
    2*u=q-a-b+t ∧ 2*x=q-a-b-t := by omega
theorem imaginary_part (a b v y q t : Int)
    (hq : q=a+b+v+y) (ht : t=y-v) :
    2*v=q-a-b-t ∧ 2*y=q-a-b+t := by omega
theorem unique_matrix (u v x y U V X Y : Int)
    (h1 : u+x=U+X) (h2 : v+y=V+Y) (h3 : y-v=Y-V) (h4 : u-x=U-X) :
    u=U ∧ v=V ∧ x=X ∧ y=Y := by omega
theorem three_blind (u x r : Int) : (u+r)-(x+r)=u-x := by omega
theorem fourth_sees (u x r : Int) (hr : r ≠ 0) :
    (u+r)+(x+r) ≠ u+x := by omega
-- Real-amplitude witness in units 1/(5 sqrt(2)).
theorem real_iso : (3:Int)^2+4^2+4^2+(-3)^2=50 ∧
    3*4+4*3+4*(-3)+(-3)*4=(0:Int) := by decide
theorem real_same_counts (p q : Int) :
  9*p+16*q=9*p+(-4)^2*q ∧ 16*p+9*q=(-4)^2*p+9*q := by
  simp
theorem zero_gain (a b : Int) : 0*a=0*b := by simp
theorem link_cancellation (e w n s k : Int) : e+k-(w+k)=e-w ∧ n+k-(s+k)=n-s := by omega
end Transfer
