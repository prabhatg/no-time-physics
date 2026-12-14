import Std
open Std.Internal
namespace Records
-- Inputs in equal signed integer subunits. h=1/32, s=1/2.
def issue (a u v e : Int) : Prop :=
    16*(a-u-2*e)>a+e ∧ a-v+2*e<v-e
theorem robust (a u v e A U V B H : Int)
    (pass : issue a u v e)
    (al : a-e≤A) (ah : A≤a+e) (uh : U≤u+e) (vl : v-e≤V)
    (origin : B≥16*(A-U)) (offset : H≤A-V) :
    B>A ∧ H<V := by unfold issue at pass;omega
theorem rescale (a u v e : Int) : issue (2*a) (2*u) (2*v) (2*e) ↔ issue a u v e := by
  unfold issue;omega
theorem inside (a u v e f : Int) (p : issue a u v e) (h : f≤e) :
    issue a u v f := by unfold issue at *;omega
theorem measured : issue 4046000 3782000 2312000 289 := by unfold issue;decide
-- Commit as a predicate of previously received keyed values. Subsequent
-- tags are outside its domain. Absence supplies no negative evidence.
def complete (xs : List (Nat × Int)) (e : Int) : Prop :=
  xs.length=3 ∧ ∃ a u v, (0,a)∈xs ∧ (1,u)∈xs ∧ (2,v)∈xs ∧ issue a u v e
theorem confluent (xs ys : List (Nat × Int)) (p : xs.Perm ys) (e : Int) :
    complete xs e ↔ complete ys e := by
  unfold complete
  simp only [p.length_eq,p.mem_iff]
theorem absent (xs : List (Nat × Int)) (e : Int) (h : xs.length<3) : ¬complete xs e := by
  intro p
  have := p.1
  omega
theorem missing (xs : List (Nat × Int)) (e : Int) (h : ∀ v, (2,v)∉xs) : ¬ complete xs e := by
  rintro ⟨_,a,u,v,_,_,h2,_⟩
  exact h v h2
theorem samePrefix (xs ys zs : List (Nat × Int)) (e : Int) :
    complete ((xs++ys).take xs.length) e ↔ complete ((xs++zs).take xs.length) e := by
  simp
theorem relativeOnly (a b c d : Int) (p : a>b) (j : c>d) : a+c>b+d := by omega
theorem highAcceptance (n h p q : Int)
    (pn : 100000*p≥52038*h) (qn : 100000*q≤36022*h)
    (hh : 116016*h>100000*n) : p+h-q>n := by omega

#print axioms robust
#print axioms rescale
#print axioms inside
#print axioms measured
#print axioms confluent
#print axioms absent
#print axioms missing
#print axioms samePrefix
#print axioms relativeOnly
#print axioms highAcceptance
end Records
