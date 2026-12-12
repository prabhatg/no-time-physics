import Std
namespace Protection

theorem colorByDeterminants (q u d n k l : Int)
    (up : q+u = n*k) (down : q+d = n*l) :
    6+2*q+u+d = 6+n*(k+l) := by
  rw [Int.mul_add]
  omega

theorem vectorPair (a b n k : Int) (mass : a+b=2+n*k) :
    (a-1)+(b-1)=n*k := by omega

theorem order (n : Nat) (big : 4 ≤ n) (div : n ∣ 6) : n=6 := by
  have le := Nat.le_of_dvd (by decide : 0<6) div
  have cases : n=4 ∨ n=5 ∨ n=6 := by omega
  rcases cases with h|h|h
  · subst n
    contradiction
  · subst n
    contradiction
  · exact h

theorem weak (q l k : Int) : 2+9*(q-1)+3*(l-1) ≠ 6*k := by omega

theorem noMinimal (n : Nat) (q l k : Int) (big : 4 ≤ n)
    (color : n ∣ 6) (weakPhase : 2+9*(q-1)+3*(l-1) = (n:Int)*k) : False := by
  have h := order n big color
  subst n
  exact weak q l k weakPhase

theorem extraHiggs (q l : Int) :
    (9*(q-1)+3*(l-1))%6=0 ↔ (q+l)%2=0 := by omega

theorem singletCount (n : Int) (lo : 0≤n) (cube : (7-n)%9=0) : 7≤n := by omega

theorem oddXT (j : Nat) : (5+3*(2*j+1))%6=2 ∧ (5+3*(2*j))%6≠2 := by omega

theorem inversion (d y : Int) : (d+y)+(-d+y)=2*y := by omega

theorem twoScalars (h : Int) (p : Int) (positive : 0<p)
    (cancel : 2*h=4*p) : 2*(h*h)>4*(p*p) := by
  have hp : h = 2*p := by omega
  have hs := Int.mul_pos positive positive
  rw [hp,Int.mul_assoc 2 p (2*p),Int.mul_left_comm p 2 p]
  omega

-- Two moment constraints imply at least four nonzero entries.
-- s and p are masses squared in a common integer unit.
theorem fourRequired (n p ss sq slack : Int)
    (pos : 0 < p) (first : ss = 4*p) (second : sq = 4*(p*p))
    (sumOfSquares : slack=sq-2*p*ss+n*(p*p)) (ok : 0≤slack) : 4≤n := by
  have pp := Int.mul_pos pos pos
  rw [first,second,Int.mul_assoc 2 p (4*p),Int.mul_left_comm p 4 p] at sumOfSquares
  apply Classical.byContradiction
  intro h
  have hl : n<4 := by omega
  have bad := Int.mul_lt_mul_of_pos_right hl pp
  omega

theorem spectralEquality (x p slack rest : Int)
    (square : slack = (x-p)*(x-p)+rest) (zero : slack=0) (positive : 0≤rest) :
    x=p := by
  by_cases ht : x > p
  · have h : 0 < x - p := by omega
    have r := Int.mul_pos h h
    omega
  · by_cases hl : x < p
    · have h : 0 < -(x-p) := by omega
      have r := Int.mul_pos h h
      rw [Int.neg_mul_neg] at r
      omega
    · omega

inductive Reach {α : Type} (edge : α → α → Prop) (i : α) : α → Prop where
  | refl : Reach edge i i
  | tail {j k : α} : Reach edge i j → edge j k → Reach edge i k

-- If two diagonal charge assignments intertwine on every occupied
-- mixing edge, they agree throughout a connected component.
theorem path {α β : Type} (L : α → β) (edge : α → α → Prop)
    (agree : ∀ i j, edge i j → L i = L j)
    (i j : α) (reach : Reach edge i j) : L i=L j := by
  induction reach with
  | refl => rfl
  | tail _ h ih => exact ih.trans (agree _ _ h)

theorem transfer (m v h r s : Int) : m-r-s+(v+r)+(h+s) = m+v+h := by omega
theorem stateBudget (c v n z : Nat) (equal : 2*c+z=2*v+2*n) :
    c ≤ v+n := by omega

theorem quarticBound (d x r norm v : Int) (lo : -r ≤ x)
    (sq : 0 ≤ norm) (coefficient : d=2*r)
    (completion : 3*v = 3*d+5*x+norm) : r ≤ 3*v := by omega

end Protection
#print axioms Protection.stateBudget
#print axioms Protection.quarticBound
#print axioms Protection.colorByDeterminants
#print axioms Protection.vectorPair
#print axioms Protection.order
#print axioms Protection.weak
#print axioms Protection.noMinimal
#print axioms Protection.extraHiggs
#print axioms Protection.singletCount
#print axioms Protection.oddXT
#print axioms Protection.inversion
#print axioms Protection.twoScalars
#print axioms Protection.fourRequired
#print axioms Protection.spectralEquality
#print axioms Protection.path
#print axioms Protection.transfer
