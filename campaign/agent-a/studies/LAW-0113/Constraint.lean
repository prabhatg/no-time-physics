import Std
namespace Constraint
-- Scalar identities apply to integer data or to rational data after clearing denominators.
theorem cross (a a' b b' u u' s s' : Int) :
    (a'+u'*s'+b')-(a+u'*s+b')-(a'+u*s'+b)+(a+u*s+b)
      = (u'-u)*(s'-s) := by
  simp only [Int.sub_mul,Int.mul_sub]
  omega

theorem additive {X Y : Type} (H : X → Y → Int) (p : X) (q : Y)
    (zero : ∀ x y, H x y - H p y - H x q + H p q = 0) :
    ∃ f : X → Int, ∃ g : Y → Int, ∀ x y, H x y = f x + g y := by
  refine ⟨fun x => H x q, fun y => H p y - H p q, ?_⟩
  intro x y
  have a := zero x y
  change H x y = H x q + (H p y - H p q)
  omega

theorem different (u u' s s' : Int) (x : u' ≠ u) (y : s' ≠ s) :
    (u'-u)*(s'-s) ≠ 0 := by
  intro e
  rcases Int.mul_eq_zero.mp e with q | q <;> omega

theorem nonneg (a : Int) : 0 ≤ a*a := by
  by_cases q : 0 ≤ a
  · exact Int.mul_nonneg q q
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem positive (a : Int) (h : a ≠ 0) : 0 < a*a := by
  have hn:=nonneg a
  have n : a*a ≠ 0 := fun v => (Int.mul_eq_zero.mp v).elim h h
  omega

theorem sameMean (x y m : Int) (avg : x+y=2*m) (second : x*x+y*y=2*(m*m)) :
    x=m ∧ y=m := by
  have a:=congrArg (fun t : Int => t*m) avg
  change (x+y)*m=2*m*m at a
  rw [Int.add_mul,Int.mul_assoc] at a
  have n:=nonneg (x-m)
  have q:=nonneg (y-m)
  by_cases h : x-m=0
  · omega
  · have p:=positive (x-m) h
    simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm m x,Int.mul_comm m y] at p q
    omega

theorem paid {α : Type} (F : Int → α) (a b d : Int) :
    F ((a+d)+(b-d))=F (a+b) := by congr 1; omega

-- Two real components of (phase difference) times program overlap.
theorem orthogonal (x y c d : Int) (diff : c ≠ 0 ∨ d ≠ 0)
    (real : c*x - d*y=0) (imag : d*x+c*y=0) : x=0 ∧ y=0 := by
  have h : 0 < c*c+d*d := by
    have a:=nonneg c
    have b:=nonneg d
    rcases diff with z|z
    · have p:=positive c z; omega
    · have p:=positive d z; omega
  have eq1 : (c*c+d*d)*x=0 := by
    have a : c*(c*x)=c*(d*y) := by rw [show c*x=d*y by omega]
    have b : d*(d*x+c*y)=0 := by rw [imag,Int.mul_zero]
    rw [Int.mul_add] at b
    rw [Int.add_mul,Int.mul_assoc,Int.mul_assoc,a,show c*(d*y)=d*(c*y) by ac_rfl]
    omega
  have eq2 : (c*c+d*d)*y=0 := by
    have a : d*(d*y)=d*(c*x) := by rw [show d*y=c*x by omega]
    have b : c*(d*x+c*y)=0 := by rw [imag,Int.mul_zero]
    rw [Int.mul_add] at b
    rw [Int.add_mul,Int.mul_assoc,Int.mul_assoc,a,show d*(c*x)=c*(d*x) by ac_rfl]
    omega
  rcases Int.mul_eq_zero.mp eq1 with e | e <;> rcases Int.mul_eq_zero.mp eq2 with f | f <;> omega

theorem coherent (j k c m g : Int) :
    g*(j+k-c-m)-g*(j-c)=g*(k-m) := by
  simp only [Int.mul_add,Int.mul_sub]
  omega
theorem fits (L W j k : Nat) (hj : j<W) (hk : k≤L) : j+k<L+W := by omega
theorem recover (j k : Nat) : (j+k)-k=j := by omega

-- Each nonnegative row maps a componentwise comparison to the same comparison.
def dot (xs : List (Int × Int × Int)) (second : Bool) : Int :=
  match xs with
  | [] => 0
  | (a,x,y)::tail => a*(if second then y else x)+dot tail second

theorem compareRow (xs : List (Int × Int × Int)) (u v : Int)
    (bound : ∀ a x y, (a,x,y) ∈ xs → 0 ≤ a ∧ x*v ≤ y*u) :
    dot xs false * v ≤ dot xs true * u := by
  induction xs with
  | nil => simp [dot]
  | cons h t ih =>
    rcases h with ⟨a,x,y⟩
    have p:=bound a x y (by simp)
    have q:=Int.mul_le_mul_of_nonneg_left p.2 p.1
    have b:=ih (by intro w f g r; exact bound w f g (by simp [r]))
    simp only [dot, Bool.false_eq_true, ↓reduceIte, Int.add_mul, Int.mul_assoc]
    omega

theorem maxRow (x v Ax Av den num : Int) (hx : 0<x) (hv : 0<v)
    (hd : 0<den) (row : Ax*v ≤ Av*x) (test : den*Av<num*v) :
    den*Ax<num*x := by
  have a:=Int.mul_le_mul_of_nonneg_left row (by omega : 0≤den)
  have b:=Int.mul_lt_mul_of_pos_right test hx
  rw [← Int.mul_assoc,← Int.mul_assoc] at a
  rw [show num*v*x=num*x*v by ac_rfl] at b
  apply Classical.byContradiction; intro h
  have q:=Int.mul_le_mul_of_nonneg_right (by omega : num*x≤den*Ax) (by omega : 0≤v)
  omega

theorem loss (a b : Int) :
    (a+b)*(a+b)+(a-b)*(a-b)=2*(a*a+b*b) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul]
  omega

theorem returnImpossible (incoming outgoing : Int) (balance : incoming=outgoing)
    (absorbing : outgoing=0) : incoming=0 := by omega
theorem delay (arrival leg dwell : Int) (h : arrival < leg)
    (p : leg>0) (w : 0 ≤ dwell) : arrival < 3*leg+2*dwell := by omega
#print axioms cross
#print axioms additive
#print axioms different
#print axioms nonneg
#print axioms positive
#print axioms sameMean
#print axioms paid
#print axioms orthogonal
#print axioms coherent
#print axioms fits
#print axioms recover
#print axioms compareRow
#print axioms maxRow
#print axioms loss
#print axioms returnImpossible
#print axioms delay
-- Sum of squared moduli entering the memory block, scaled to integer units.
-- Rows and columns in that block have the same total norm in a unitary.
theorem finiteMemory (xs : List Int) (inside dimension : Int)
    (closed : inside=dimension)
    (rows : inside+(xs.map (fun z => z*z)).sum=dimension) :
    ∀ x ∈ xs, x=0 := by
  have lemma0 : ∀ ys : List Int, 0 ≤ (ys.map (fun z => z*z)).sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons y rest ih =>
      have a:=nonneg y
      simp only [List.map_cons,List.sum_cons]
      omega
  have sum0 : (xs.map (fun z => z*z)).sum=0 := by omega
  clear rows
  induction xs with
  | nil => simp
  | cons y rest ih =>
    simp only [List.map_cons,List.sum_cons] at sum0
    have a:=nonneg y
    have b:=lemma0 rest
    have c : y*y=0 := by omega
    have d:=ih (by omega)
    intro x hx
    rcases List.mem_cons.mp hx with r | r
    · rcases Int.mul_eq_zero.mp c with z|z <;> omega
    · exact d x r
#print axioms finiteMemory
end Constraint
