import Std
open Std.Internal
namespace Contacts
-- All allowed sums with independent positive integer multiplicities.
inductive Sum : List Int → Int → Prop where
  | nil : Sum [] 0
  | cons {xs : List Int} {v : Int} (x w : Int) (hw : w>0) (tail : Sum xs v) :
     Sum (x::xs) (w*x+v)
theorem inhabitedSum (xs : List Int) : ∃ v, Sum xs v := by
  induction xs with
  | nil => exact ⟨0,Sum.nil⟩
  | cons x xs ih =>
    obtain ⟨v,h⟩ := ih
    exact ⟨_, Sum.cons x 1 (by decide) h⟩
theorem stable (xs : List Int) :
   (∀ v, Sum xs v → v=0) ↔ ∀ x ∈ xs, x=0 := by
  induction xs with
  | nil =>
    constructor
    · simp
    · intro _ v h;cases h;rfl
  | cons x xs ih =>
    constructor
    · intro h
      obtain ⟨v,hv⟩ := inhabitedSum xs
      have h1:=h _ (Sum.cons x 1 (by decide) hv)
      have h2:=h _ (Sum.cons x 2 (by decide) hv)
      have hx : x=0 := by omega
      have rest : ∀ y ∈ xs, y=0 := by
        apply ih.mp
        intro u hu
        have h3:=h _ (Sum.cons x 1 (by decide) hu)
        omega
      simp [hx,rest]
      exact rest
    · intro h v hv
      have hx := h x (by simp)
      have ht := ih.mpr (fun y hy => h y (by simp [hy]))
      cases hv with
      | cons _ w _ hu => simp [hx,ht _ hu]
theorem charged (a b : Int) (ha : a≠0) :
   a*a*(a*a-b*b)=0 ↔ a*a=b*b := by simp [Int.mul_eq_zero,ha,Int.sub_eq_zero]
def eff (u k c h r : Int) := u+k+c+h+2*r
theorem cancel (x y k c h j r : Int) :
    eff x k c h r-eff y k c j r=x-y+(h-j) := by unfold eff;omega
theorem same (x y k c h j r : Int) :
    eff x k c h r-eff y k c j r=x-y ↔ h=j := by unfold eff;omega
theorem redefine (x k c h r t : Int) :
    eff (x+t) k c (h-t) r=eff x k c h r := by unfold eff;omega
theorem liouville (a x k c h r : Int) :
    a+2*k+4*c+4*r-2*eff x k c h r=a-2*x+2*(c-h) := by unfold eff;omega
theorem source (a b x y : Int) (h : a= -x) (j : b= -y) : a-b= -(x-y) := by omega
theorem common (x y s : Int) : (x+s)-(y+s)=x-y := by omega
theorem alias (x y t : Int) : x+t=y+t ↔ x=y := by omega
theorem forward (x : Int) : -24*x+16*x=4*(-2*x) := by omega
theorem heat (n : Int) : 2*n*(-12)+8*(-1)+(-10)= -3*(8*n+6) := by omega
def gap (l : List (Int × Int)) := (l.map fun (a,b) => a-b).sum
theorem concatenate (l r : List (Int × Int)) : gap (l++r)=gap l+gap r := by
  induction l with
  | nil => simp [gap]
  | cons a l ih => simp [gap] at *;rw [ih,Int.add_assoc]
theorem order (l r : List (Int × Int)) (p : l.Perm r) : gap l=gap r := by
  induction p with
  | nil => rfl
  | cons a _ ih => simp [gap] at *; rw [ih]
  | swap a b l => simp [gap];omega
  | trans _ _ h k => exact Eq.trans h k
theorem integrate (l : List (Int × Int)) :
    gap (l.map fun (w,b) => (6*w+b,8*w+b))= -2*(l.map Prod.fst).sum := by
  induction l with
  | nil => decide
  | cons a l ih =>
    obtain ⟨w,b⟩:=a
    simp [gap] at *
    omega

#print axioms inhabitedSum
#print axioms stable
#print axioms charged
#print axioms cancel
#print axioms same
#print axioms redefine
#print axioms liouville
#print axioms source
#print axioms common
#print axioms alias
#print axioms forward
#print axioms heat
#print axioms concatenate
#print axioms order
#print axioms integrate
end Contacts
