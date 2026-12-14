import Std
namespace Law153

-- With two equal slots first, distinct matching columns cannot both miss the block.
theorem repeatedRow (i j : Fin 3) (hne : i ≠ j) :
    i.val < 2 ∨ j.val < 2 := by omega

-- Closed reachable set contains a. Two units must end at b,c.
theorem reachable (b c incoming : Int)
    (hb : b ≤ 1) (hc : c ≤ 1) (hn : 0 ≤ incoming)
    (flow : 2 + incoming = b + c) :
    b = 1 ∧ c = 1 := by omega

-- Down column with F = a+b in the connected component of a.
-- Entries of the five indicators are 0/1 and down matching uses three in the same component.
theorem connected (d : Fin 5 → Int) (bits : ∀ i, 0 ≤ d i ∧ d i ≤ 1)
    (balance : d 0 + d 1 + d 2 + d 3 + d 4 = 5) :
    ∀ i, d i = 1 := by
  have h0 := bits 0
  have h1 := bits 1
  have h2 := bits 2
  have h3 := bits 3
  have h4 := bits 4
  intro i
  match i with
  | 0 => omega
  | 1 => omega
  | 2 => omega
  | 3 => omega
  | 4 => omega

theorem thirdTen (b c one : Int) (hb : b=1) (hc : c=1)
    (ab : 1+one=b+c) : one=1 := by omega

-- On the exceptional row, order variables are 12,21,23,24,25,35,45,51.
-- The proper submonomial is S12 S35 S45 S51^2.
theorem exceptional (a b c d e f g p : Nat)
    (one : a=b+p) (two : a=b+c+d+e+2)
    (three : f=c+1) (four : g=d+1) :
    2 ≤ a ∧ 2 ≤ p ∧ 1 ≤ f ∧ 1 ≤ g := by omega

-- Path charges telescope. The two operations below are slotwise over Z.
theorem shorter (a b c f r s : Int)
    (family : f=a+b) (toC : a+r=c) (toB : a+s=b) :
    f+r=b+c ∧ a+a+(r+s)=b+c := by omega

theorem replace (t f g h u v diag : Int)
    (down : t+g+h+u=diag) (path : f+v=h) :
    t+g+f+(u+v)=diag := by omega

-- If the dressings are made of submonomials, additional nonnegative weights
-- cannot make ALL permitted matter terms more costly than the linked terms.
theorem weight (uu rest r dd bb : Nat)
    (factor : uu=r+rest) (linked : bb≤dd+r) : bb≤dd+uu := by omega

-- A polynomial supported in a monomial ideal vanishes on its common zero set.
theorem vanish {K : Type} [Zero K] [Mul K] [Add K]
    (zm : ∀ a : K, 0*a=0) (zz : (0:K)+0=0)
    (pairs : List (K × K)) (blocked : ∀ p ∈ pairs, p.1=0) :
    (pairs.map fun p => p.1*p.2).foldr (· + ·) 0 = 0 := by
  induction pairs with
  | nil => rfl
  | cons p ps ih =>
    have h := blocked p (by simp)
    have t := ih (by intro q hq; exact blocked q (by simp [hq]))
    simp only [List.map_cons, List.foldr_cons, h, zm, t, zz]

-- Any finite cyclic remnant left by connected neutral edges.
theorem remnant (n t f h : Int) (nf : (f-2*t)%n=0) (nh : (h-2*t)%n=0) :
    (f-h)%n=0 := by
  have he : f-h=(f-2*t)-(h-2*t) := by omega
  rw [he, Int.sub_emod, nf, nh]
  simp

#print axioms repeatedRow
#print axioms reachable
#print axioms connected
#print axioms thirdTen
#print axioms exceptional
#print axioms shorter
#print axioms replace
#print axioms weight
#print axioms vanish
#print axioms remnant
end Law153
