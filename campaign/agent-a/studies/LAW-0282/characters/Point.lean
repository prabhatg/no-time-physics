import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Point
-- For g in O(4), let t=tr g, s=tr(g²), d=det g, e=e₂(g).
-- Newton's identities and e₃=dt imply a compact character.
theorem symSquare (t s d : ℚ) :
    let e := (t^2-s)/2
    let p3 := t^3-3*t*e+3*d*t
    let p4 := t*p3-e*s+d*t^2-4*d
    let u := (t^2+s)/2
    (u^2+(s^2+p4)/2)/2 = s*u+d*(t^2-1) := by
  dsimp
  ring

abbrev Sum3 := ℤ × ℤ × ℤ
def add (a b : Sum3) : Sum3 :=
  (a.1+b.1, a.2.1+b.2.1, a.2.2+b.2.2)
def times (m : ℤ) (a : Sum3) : Sum3 :=
  (m*a.1, m*a.2.1, m*a.2.2)
def tot (xs : List Sum3) : Sum3 := xs.foldr add (0,0,0)
-- T=2 tr g, S=2 tr(g²). Store 16·χ_W and 128·χ_{U⊗W}.
def ch (T S d : ℤ) : Sum3 :=
  let u8 := T*T+2*S
  let w16 := S*u8+4*d*(T*T-4)
  (1,w16,u8*w16)
def target (n u k : ℤ) : Sum3 := (n,16*n*u,128*n*k)
def pm (f : ℤ → Sum3) : Sum3 := add (f 1) (f (-1))
def signed (a b c d : ℤ) : Sum3 :=
  let e := a*b*c*d
  tot [ch (2*(a+b+c+d)) 8 e,
    times 6 (ch (2*(c+d)) (4+4*a*b) (-e)),
    times 3 (ch 0 (4*(a*b+c*d)) e),
    times 8 (ch (2*d) 2 e),
    times 6 (ch 0 0 (-e))]
def half (a b c d : ℤ) : Sum3 :=
  let e := a*b*c*d
  let T := a+b+c+d
  let g := a*b+c*d
  let h := a*c+a*d+b*c+b*d
  times 8 (tot [ch T (2+g+h) (-e),times 3 (ch T (2+g-h) e),times 2 (ch T (2-g-h) e)])
def allSigns (f : ℤ → ℤ → ℤ → ℤ → Sum3) : Sum3 :=
  pm fun a => pm fun b => pm fun c => pm fun d => f a b c d
def b4 := allSigns signed
def f4 := add b4 (allSigns half)
def orthogonalGrid := times 2 (signed 1 1 1 1)
-- Cycle types of five letters, subtract the trivial representation
def simplex := times 2 (tot [
    ch 8 8 1, times 10 (ch 4 8 (-1)), times 15 (ch 0 8 1),
    times 20 (ch 2 2 1), times 20 (ch (-2) 2 (-1)),
    times 30 (ch 0 0 (-1)), times 24 (ch (-2) (-2) 1)])
set_option maxRecDepth 5000
set_option maxHeartbeats 2000000
theorem hypercube : b4 = target 384 3 9 := by decide +kernel
theorem hadamard : allSigns half = (768,18432,294912) := by decide +kernel
theorem cells : f4 = target 1152 2 5 := by decide +kernel
theorem regularGrid : simplex = target 240 3 11 := by decide +kernel
theorem coordinateGrid : orthogonalGrid = target 48 7 38 := by decide +kernel
#print axioms symSquare
#print axioms hypercube
#print axioms hadamard
#print axioms cells
#print axioms regularGrid
#print axioms coordinateGrid
end Point
