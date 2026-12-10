import Std

namespace Ports

/- LAW-0047. D and k are positive rationals on a common denominator,
   with numerators d and t. r=a/b is the traveller display factor.
   The outward stretches are D/r and D*r for direct paths. -/
theorem transparent (a b d t : Nat) (ha : 0 < a) (hb : 0 < b) (hd : 0 < d)
    (f : d*b = t*a) (g : d*a = t*b) : a = b ∧ t = d := by
  have e : t = d := by
    apply Nat.eq_of_mul_eq_mul_right (show 0 < a+b by omega)
    rw [Nat.mul_add, Nat.mul_add, ← f, ← g, Nat.add_comm]
  rw [e] at g
  exact ⟨Nat.eq_of_mul_eq_mul_left hd g, e⟩

/- h/n and x/n denote individual home and traveller stamps.
   The positive integer n allows any rational stamp. Units below
   clear denominators in both pieces of each map. -/

-- Home transmitter to relay exit, in units of 1/(9n).
def exit9 (n h : Int) := if h ≤ 12*n then 18*h else 8*h + 120*n

-- Relay exit (units 1/(9n)) to traveller reading (units 1/(72n)).
def detected72 (n d : Int) :=
  if d ≤ 24*9*n then 12*d else 36*72*n + 3*(d - 24*9*n)

-- Direct comparison in units of 1/(72n).
def direct72 (n h : Int) :=
  if h ≤ 12*n then 3*72*h else 36*72*n + 24*(h - 12*n)

-- Traveller to first home crossing and recorded release, in units of 1/(3n).
def first3 (n x : Int) :=
  if x ≤ 36*n then 8*x else 96*3*n + 2*(x - 36*n)
def release3 (n x : Int) :=
  if x ≤ 36*n then 9*x else 108*3*n + (x - 36*n)

-- Direct home arrival from the two straight segments at speed 4/5.
-- Traveller coordinate x/n = (3/5) t, intercept 96 on the return.
def direct3 (n x : Int) := if x ≤ 36*n then 9*x else x + 3*96*n

theorem outgoing (n h : Int) (_hn : 0 < n) (lo : 0 ≤ h) (hi : h ≤ 120*n) :
    9*h ≤ exit9 n h ∧ exit9 n h ≤ 120*9*n ∧
    detected72 n (exit9 n h) = direct72 n h := by
  unfold detected72 exit9 direct72
  repeat' split
  all_goals omega

theorem incoming (n x : Int) (_hn : 0 < n) (lo : 0 ≤ x) (hi : x ≤ 72*n) :
    first3 n x ≤ release3 n x ∧ release3 n x ≤ 120*3*n ∧
    release3 n x = direct3 n x := by
  unfold first3 release3 direct3
  repeat' split
  all_goals omega

theorem orderedOut (n h j : Int) (earlier : h < j) :
    exit9 n h < exit9 n j ∧ direct72 n h < direct72 n j := by
  unfold exit9 direct72
  repeat' split
  all_goals omega

theorem orderedIn (n x y : Int) (earlier : x < y) :
    first3 n x < first3 n y ∧ release3 n x < release3 n y := by
  unfold first3 release3
  repeat' split
  all_goals omega

theorem turn :
    exit9 1 12 = 9*24 ∧ detected72 1 (exit9 1 12) = 72*36 ∧
    first3 1 36 = 3*96 ∧ release3 1 36 = 3*108 ∧
    first3 1 36 * 3 - exit9 1 12 = 9*2*36 ∧
    release3 1 36 - 3*12 = 3*2*48 ∧
    direct3 1 36 - 3*12 = 3*2*48 := by decide

end Ports
