import Std

/- Exact free-polynomial identities. Monomial = sorted variable word.
   Only the 1111 row of the odd projection is scaled by D. -/
namespace Escape
set_option maxRecDepth 16000
set_option maxHeartbeats 12000000

abbrev Term := List Nat × Int
abbrev Pol := List Term
def con (a : Int) : Pol := if a == 0 then [] else [([],a)]
def x (j : Nat) : Pol := [([j],1)]
def insertN (k : Nat) : List Nat → List Nat
  | [] => [k]
  | v::w => if k ≤ v then k::v::w else v::insertN k w
def sortN (l : List Nat) := l.foldr insertN []
def mul (p q : Pol) : Pol :=
  p.flatMap fun (u,a) => q.map fun (v,b) => (sortN (u++v), a*b)
def sc (a : Int) (p : Pol) : Pol := if a == 0 then [] else p.map fun (w,b) => (w,a*b)
def sum (n : Nat) (f : Nat → Pol) : Pol := (List.range n).flatMap f
def collect (w : List Nat) (a : Int) : Pol → Pol
  | [] => if a == 0 then [] else [(w,a)]
  | (u,b)::l =>
    if u == w then (if a+b == 0 then l else (u,a+b)::l)
    else (u,b)::collect w a l
def norm (p : Pol) : Pol := p.foldl (fun l k => collect k.1 k.2 l) []

def D : Int := 1435428
def C : List (List Int) := [[-23,15,21,-14],[-17,1,-15,26],[-14,-4,-21,-28],[25,26,3,-30]]
def B : List (List Int) := [[-27318,-14574,-14904,14028],[17220,46704,-10152,41916],
  [22400,-32608,-24876,-15496],[-5601,25071,-23706,-1380]]
def entry (A : List (List Int)) (i j : Nat) : Int := (A[i]?.getD [])[j]?.getD 0
def testInv (A E : List (List Int)) : Bool :=
  (List.range 4).all fun i => (List.range 4).all fun j =>
    ((List.range 4).map (fun k => entry A i k * entry E k j)).sum == if i == j then D else 0

theorem inverse : testInv C B = true ∧ testInv B C = true := by decide +kernel
def m (i j : Nat) := x (2*i+j)
def r (i j : Nat) := x (4+2*i+j)
def n (i j : Nat) := x (8+2*i+j)
def t := x 12
def nnr (i j : Nat) := sum 2 fun k => mul (n k i) (r k j)
def rrm (i j : Nat) := sum 2 fun k => mul (r k i) (m k j)
def negsq (p : Pol) := sc (-1) (mul t (mul t p))
def a01 (i j : Nat) := negsq (rrm i j)
def a23 (i j : Nat) := mul t (n i j)
def v (i : Nat) := sum 4 fun j => sc (entry B i j) (a01 (j/2) (j%2))
def z := sum 4 fun i => mul (a23 (i/2) (i%2)) (v i)

/- Polynomial coefficient at given exponents. Unlisted odd deck terms vanish. -/
def p (a b c d : Nat) : Pol :=
  if a == 1 && b == 1 && c == 1 && d == 1 then z
  else if (a+b+c+d)%2 == 1 then []
  else if a == 1 && b == 1 then a01 (c/2) (d/2)
  else if a == 1 && c == 1 then negsq (m (b/2) (d/2))
  else if a == 1 && d == 1 then negsq (nnr (b/2) (c/2))
  else if b == 1 && c == 1 then mul t (m (a/2) (d/2))
  else if b == 1 && d == 1 then mul t (nnr (a/2) (c/2))
  else if c == 1 && d == 1 then a23 (a/2) (b/2)
  else con (entry C (c+d/2) (a+b/2))

/- Residual on each row (c,d) of the two minus vectors for each split.
   The 1111 coefficient cannot occur in these minus columns. -/
def minus1 (j c d : Nat) : Pol :=
  norm (p 1 (2*j) c d ++ mul t (p (2*j) 1 c d))
def minus2 (j b d : Nat) : Pol :=
  norm (p 1 b (2*j) d ++ sum 2 fun u => mul (mul t (r u j)) (p (2*u) b 1 d))
/- Plus equation multiplied by D. v is D times the actual v. -/
def plus (c d : Nat) : Pol :=
  norm (sc (if c == 1 && d == 1 then 1 else D) (p 1 1 c d) ++
    sc (-1) (sum 4 fun i => mul (p (2*(i/2)) (2*(i%2)) c d) (v i)))
def nine (f : Nat → Nat → Pol) := (List.range 9).map (fun i => f (i/3) (i%3))
theorem m10 : nine (minus1 0) = List.replicate 9 [] := by decide +kernel
theorem m12 : nine (minus1 1) = List.replicate 9 [] := by decide +kernel
theorem m20 : nine (minus2 0) = List.replicate 9 [] := by decide +kernel
theorem m22 : nine (minus2 1) = List.replicate 9 [] := by decide +kernel
theorem p11 : nine plus = List.replicate 9 [] := by decide +kernel
theorem fixedFails : norm (p 1 0 1 0) = [([0,12,12],-1)] := by decide +kernel

/- Formal monomial differentiation, followed by M=R=N=I. -/
def evalWord (l : List Nat) : Pol :=
  if l.all (fun i => i == 12 || i%4 == 0 || i%4 == 3)
  then [(l.filter (· == 12),1)] else []
def partialAt (j : Nat) (q : Pol) : Pol :=
  norm (q.flatMap fun (w,a) => sc (a*(w.count j : Nat)) (evalWord (w.erase j)))
def labels := (List.range 27).filter fun i => ((i/9)+(i/3)%3+i%3)%2 == 1
def outputs := labels.map (fun i => p 1 (i/9) ((i/3)%3) (i%3))
def jac := outputs.map fun q => (List.range 13).map fun j => partialAt j q

theorem ordering : labels = [1,3,5,7,9,11,13,15,17,19,21,23,25] := by decide +kernel
theorem zArc : norm (z.flatMap fun (w,a) => sc a (evalWord w)) =
  [([12,12,12],20271)] := by decide +kernel

/- Recursive first-row Laplace expansion with sparse zero skipping. -/
def laplace : Nat → List (List Pol) → Pol
  | 0, [] => con 1
  | i+1, row::rs => norm (sum row.length fun j =>
     let q := row[j]?.getD []
     if q.isEmpty then [] else
     sc (if j%2 == 0 then 1 else -1) (mul q (laplace i (rs.map (fun r => r.eraseIdx j)))))
  | _, _ => []
def det (J : List (List Pol)) := laplace J.length J
theorem scaledDet : det jac = [(List.replicate 26 12,-20271)] := by decide +kernel
theorem determinant : sc 478476 (det jac) =
    [(List.replicate 26 12,(-6757)*D)] := by
  rw [scaledDet]
  decide +kernel
def swap : List (List Pol) → List (List Pol)
  | a::b::l => b::a::l
  | l => l
theorem opposite : det (swap jac) = [(List.replicate 26 12,20271)] := by decide +kernel

def value (u : Int) (l : List Nat) : Int := l.foldr (fun _ a => u*a) 1
theorem power (u : Int) (k : Nat) : value u (List.replicate k 12) = u^k := by
  induction k with
  | zero => simp [value]
  | succ k ih =>
    rw [List.replicate_succ]
    change u * value u (List.replicate k 12) = _
    rw [ih,Int.pow_succ,Int.mul_comm]
def ev (u : Int) (l : Pol) : Int := (l.map fun (w,a) => a * value u w).sum
theorem specialization (u : Int) :
    478476 * ev u (det jac) = D * (-6757) * u^26 := by
  rw [scaledDet]
  change 478476 * (-20271 * value u (List.replicate 26 12) + 0) = D * (-6757) * u^26
  rw [power,Int.add_zero,← Int.mul_assoc]
  rfl
#print axioms inverse
#print axioms m10
#print axioms m12
#print axioms m20
#print axioms m22
#print axioms p11
#print axioms fixedFails
#print axioms ordering
#print axioms zArc
#print axioms scaledDet
#print axioms determinant
#print axioms opposite
#print axioms power
#print axioms specialization
end Escape
