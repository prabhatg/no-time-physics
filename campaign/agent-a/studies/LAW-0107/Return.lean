import Std
namespace ReturnStudy
-- Integer units for masses, proper energies and times, with separate time units per lemma.
theorem recoil (m e : Int) :
    (m-e)*(m-e)-e*e=m*m-2*(m*e) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm e m]
  omega

theorem ceiling (m e : Int) (pos : 0<m) :
    0 < (m-e)*(m-e)-e*e ↔ 2*e < m := by
  rw [recoil]
  have eq : m*m-2*(m*e)=m*(m-2*e) := by
    rw [Int.mul_sub,Int.mul_left_comm m 2]
  rw [eq]
  constructor
  · intro h
    have hp : m*0 < m*(m-2*e) := by simpa using h
    have := Int.lt_of_mul_lt_mul_left hp (by omega)
    omega
  · intro h
    exact Int.mul_pos pos (by omega)

theorem inverseEnergy (m n e f : Int)
    (send : n*n=m*m-2*(m*e)) (receive : m*m=n*n+2*(n*f)) :
    m*e=n*f := by omega

-- x and y represent twice the intershell masses. Cross products compare
-- squared receiver frequencies with the same positive factor removed.
theorem spectralGap (a b x y : Int) :
    (a-x)*(b-y)-(a-y)*(b-x)=(b-a)*(y-x) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm x b,Int.mul_comm y b,
     Int.mul_comm y x]
  omega

theorem distinctLines (a b x y : Int) (order : a<b) (change : x<y) :
    (a-y)*(b-x)<(a-x)*(b-y) := by
  have h : 0<(b-a)*(y-x) := Int.mul_pos (by omega) (by omega)
  rw [← spectralGap] at h
  omega

theorem widthBound (u v target w : Int) (gap : 2*w<u-v)
    (first : u-target≤w) (second : target-v≤w) : False := by omega

-- A pulse consumes a flight time in each direction.
def mismatch (inner outer flight : Int) := inner-outer-2*flight
def innerWait (d : Int) := max 0 (-d)
def outerWait (d : Int) := max 0 d

theorem synchronize (d : Int) : d+innerWait d-outerWait d=0 := by
  unfold innerWait outerWait
  omega

theorem minimumWait (d x y : Int) (hx : x≥0) (hy : y≥0) (close : d+x-y=0) :
    x+y≥innerWait d+outerWait d := by
  unfold innerWait outerWait
  omega

theorem allWaits (d x y : Int) (hx : x≥0) (hy : y≥0) (close : d+x-y=0) :
    ∃ z : Int, 0≤z ∧ x=innerWait d+z ∧ y=outerWait d+z := by
  refine ⟨min x y, ?_⟩
  unfold innerWait outerWait
  omega

theorem sharedSchedule (d f x y : Int) (one : d+x-y=0) (two : f+x-y=0) :
    d=f := by omega

theorem residualSpread (d f x y e : Int)
    (p : d+x-y≤e) (q : -e≤f+x-y) : d-f≤2*e := by omega

-- Global reversibility forbids a many-to-one reset without the missing record.
theorem persistent {S A B : Type} (evolve : S → A × B)
    (undo : A × B → S) (rev : ∀ state, undo (evolve state)=state)
    (x y : S) (dist : x≠y) (same : (evolve x).1=(evolve y).1) :
    (evolve x).2≠(evolve y).2 := by
  intro h
  have eq : evolve x=evolve y := Prod.ext same h
  have v := congrArg undo eq
  rw [rev,rev] at v
  exact dist v

variable {S : Type}
structure Gate (S : Type) where
  apply : S → S
  undo : S → S
  left : ∀ s, undo (apply s) = s

def run (xs : List (Gate S)) (s : S) := xs.foldl (fun v g => g.apply v) s
def back (xs : List (Gate S)) (s : S) := xs.foldr (fun g v => g.undo v) s

theorem reverseCircuit (xs : List (Gate S)) (s : S) : back xs (run xs s)=s := by
  induction xs generalizing s with
  | nil => rfl
  | cons g xs ih =>
    change g.undo (back xs (run xs (g.apply s)))=s
    rw [ih,g.left]

theorem factorCircuit (p q : List (Gate S)) (s : S) :
    run (p++q) s=run q (run p s) := by simp [run,List.foldl_append]

theorem closedCharge (f : S → Int) (xs : List (Gate S)) (s : S)
    (each : ∀ g ∈ xs, ∀ v, f (g.apply v)=f v) : f (run xs s)=f s := by
  induction xs generalizing s with
  | nil => rfl
  | cons g xs ih =>
    change f (run xs (g.apply s))=f s
    rw [ih (g.apply s) (by intro a b; exact each a (by simp [b]))]
    exact each g (by simp) s

def evolve (x p b d r h : Int) := (x-d,p+d-r-h,b+r,h)
theorem transfer (x p b d r h : Int) :
    let (i,j,k,l) := evolve x p b d r h
    i+j+k+l=x+p+b := by simp [evolve]; omega

theorem angular (l r : Int) : l+r=0 → l = -r := by omega
theorem counterPhase (p q a b : Int) :
    (p+a)-(q+a)-(p+b)+(q+b)=0 := by omega

#print axioms recoil
#print axioms ceiling
#print axioms inverseEnergy
#print axioms spectralGap
#print axioms distinctLines
#print axioms widthBound
#print axioms synchronize
#print axioms minimumWait
#print axioms allWaits
#print axioms sharedSchedule
#print axioms residualSpread
#print axioms persistent
#print axioms reverseCircuit
#print axioms factorCircuit
#print axioms closedCharge
#print axioms transfer
#print axioms angular
#print axioms counterPhase
end ReturnStudy
