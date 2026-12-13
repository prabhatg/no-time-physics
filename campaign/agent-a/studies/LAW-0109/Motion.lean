import Std
namespace Motion
-- Scaled integer energy coordinates, or common rational units.
def energy (b k : Int) := b*b-k*k
def mixed (e : Int → Int) (k x y : Int) :=
  e (k+x+y)-e (k+x)-e (k+y)+e k

theorem squareLift (b k p : Int) :
    energy b (k+p) = energy b k - 2*(k*p)-p*p := by
  simp only [energy,Int.mul_add,Int.add_mul,Int.mul_comm p k]
  omega

theorem mixedBinding (b k x y : Int) :
    mixed (energy b) k x y = -2*(x*y) := by
  unfold mixed
  rw [squareLift b (k+x) y, squareLift b k y, Int.add_mul, Int.neg_mul]
  simp only [Int.mul_add]
  omega

theorem levelSlope (b k d x : Int) :
    (energy b (k+x+d)-energy b (k+d))-(energy b (k+x)-energy b k) = -2*(x*d) := by
  have h:=mixedBinding b k x d
  unfold mixed at h
  omega

theorem meanSlope (b k d x y : Int) :
    (energy b (k+x+d)-energy b (k+d))-(energy b (k+x)-energy b k) +
    ((energy b (k+y+d)-energy b (k+d))-(energy b (k+y)-energy b k)) +
    ((energy b (k+(x+y)+d)-energy b (k+d))-(energy b (k+(x+y))-energy b k))
      = -4*(x*d+y*d) := by
  rw [levelSlope,levelSlope,levelSlope,Int.add_mul]
  simp only [Int.neg_mul,Int.mul_add]
  omega

def dwell (a b c d : Int) := 3*a+b+3*d+c
theorem echoPhase (a b c d : Int) :
    dwell a b c d - dwell b a d c - dwell c d a b + dwell d c b a =
      4*(a-b-c+d) := by unfold dwell; omega

theorem doubleReturn (r s D A B i j : Int) (x : r=D*A) (y : s=D*B) :
    i*r+j*s = D*(i*A+j*B) := by
  rw [x,y,Int.mul_add,Int.mul_left_comm i D,Int.mul_left_comm j D]

theorem integerGap (r D A q : Int) (x : r=D*A) :
    q*r=D*(q*A) := by rw [x,Int.mul_left_comm q D]
theorem rationalEscape : (141*1)%5=1 := by decide
theorem mismatch (w : Int) (n : Int) (lt : n < w) (pos : 0<n) :
    n%w ≠ 0 := by rw [Int.emod_eq_of_lt (by omega) lt];omega

-- Multiplication by the squared operator preserves an eigenvector.
theorem squareEigen {V : Type} (K : V → V) (scale : Int → V → V) (a : Int) (u : V)
    (eig : K u=scale a u) (hom : ∀ v, K (scale a v)=scale a (K v))
    (comp : ∀ v, scale a (scale a v)=scale (a*a) v) :
    K (K u)=scale (a*a) u := by rw [eig,hom,eig,comp]

-- A stationary history subject to each edge constraint is fixed by its source.
def advance {V : Type} (U : V → V) (v : V) : Nat → V
  | 0 => v
  | n+1 => U (advance U v n)
theorem history {V : Type} (U : V → V) (f : Nat → V) (step : ∀ n, f (n+1)=U (f n)) :
    ∀ n, f n = advance U (f 0) n := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => rw [step,ih,advance]
theorem constant {V : Type} (U : V → V) (E : V → Int) (pres : ∀ x, E (U x)=E x)
    (v : V) : ∀ n, E (advance U v n) = E v := by
  intro n
  induction n with
  | zero => rfl
  | succ n ih => rw [advance,pres,ih]

-- A signed link current balances probability on any interval.
def fluxSum (j : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => fluxSum j n + (j n-j (n+1))
theorem flux (j : Nat → Int) (n : Nat) :
    fluxSum j n=j 0-j n := by
  induction n with
  | zero => simp [fluxSum]
  | succ n ih =>
    rw [fluxSum,ih]
    omega

theorem rangeTwo (i j k : Int)
    (a : -1≤i-j ∧ i-j≤1) (b : -1≤j-k ∧ j-k≤1) :
    -2≤i-k ∧ i-k≤2 := by omega
theorem clearance (mass floor lower : Int) (stock : floor≤mass)
    (band : -floor≤lower) : 0≤mass+lower := by omega
theorem squaredLedger (a b p : Int) :
    energy b a-energy b (a+p)=a*p+p*a+p*p := by
  rw [squareLift,Int.mul_comm p a];omega

#print axioms squareLift
#print axioms mixedBinding
#print axioms levelSlope
#print axioms meanSlope
#print axioms echoPhase
#print axioms doubleReturn
#print axioms integerGap
#print axioms rationalEscape
#print axioms mismatch
#print axioms squareEigen
#print axioms history
#print axioms constant
#print axioms flux
#print axioms rangeTwo
#print axioms clearance
#print axioms squaredLedger
end Motion
