import Std

/- LAW-0052. The control function may use the relative phase, never an
   absolute register. All stated equalities are in unwrapped marks. -/
namespace Pull

structure Triple where
  a : Int
  b : Int
  c : Int
  deriving DecidableEq

def advance (s u : Triple) : Triple := ⟨s.a + u.a, s.b + u.b, s.c + u.c⟩
def gap (s : Triple) : Int := s.b - s.a

theorem independentOrder (s u v : Triple) :
    advance (advance s u) v = advance (advance s v) u := by
  simp [advance]
  omega

inductive Law where | follow | share | drag
open Law

def shift (m : Law) (J : Int) (s : Triple) : Triple :=
  match m with
  | follow => s
  | share => ⟨s.a + J, s.b + J, s.c⟩
  | drag => ⟨s.a + J, s.b + J, s.c + J⟩

def act (m : Law) (j : Int) (s u : Triple) : Triple :=
  match m with
  | follow => ⟨s.a + u.a, s.b + u.b - 2*j, s.c + u.c⟩
  | share => ⟨s.a + u.a + j, s.b + u.b - j, s.c + u.c⟩
  | drag => ⟨s.a + u.a + j, s.b + u.b - j, s.c + u.c + j⟩

theorem gapShift (m : Law) (J : Int) (s : Triple) :
    gap (shift m J s) = gap s := by
  cases m <;> simp [gap, shift] <;> omega

theorem gapStep (m : Law) (j : Int) (s u : Triple) :
    gap (act m j s u) = gap s + gap u - 2*j := by
  cases m <;> simp [gap, act] <;> omega

theorem transport (m : Law) (j J : Int) (s u : Triple) :
    act m j (shift m J s) u = shift m (J+j) (act follow j s u) := by
  cases m <;> simp [act, shift] <;> omega

/-- The path includes the arrival gap. An empty list records that gap once. -/
def path (m : Law) (f : Int → Int) (s : Triple) : List Triple → List Int
  | [] => [gap s]
  | u :: us => gap s :: path m f (act m (f (gap s)) s u) us

theorem allGaps (m : Law) (f : Int → Int) (us : List Triple) (s : Triple) (J : Int) :
    path m f (shift m J s) us = path follow f s us := by
  induction us generalizing s J with
  | nil => simp [path, gapShift]
  | cons u us ih =>
    simp only [path, gapShift, transport, ih]

theorem sameTrace (m : Law) (f : Int → Int) (us : List Triple) (s : Triple) :
    path m f s us = path follow f s us := by
  have h := allGaps m f us s 0
  have z : shift m 0 s = s := by cases m <;> simp [shift]
  rw [z] at h
  simpa only [Int.zero_add] using h

def finish (m : Law) (f : Int → Int) (s : Triple) : List Triple → Triple
  | [] => s
  | u :: us => finish m f (act m (f (gap s)) s u) us

def integrated (f : Int → Int) (s : Triple) : List Triple → Int
  | [] => 0
  | u :: us => f (gap s) + integrated f (act follow (f (gap s)) s u) us

theorem allShifts (m : Law) (f : Int → Int) (us : List Triple) (s : Triple) (J : Int) :
    finish m f (shift m J s) us =
      shift m (J + integrated f s us) (finish follow f s us) := by
  induction us generalizing s J with
  | nil => simp [finish, integrated]
  | cons u us ih =>
    simp only [finish, gapShift, transport, ih, integrated, Int.add_assoc]

theorem terminalShift (m : Law) (f : Int → Int) (us : List Triple) (s : Triple) :
    finish m f s us = shift m (integrated f s us) (finish follow f s us) := by
  have h := allShifts m f us s 0
  have z : shift m 0 s = s := by cases m <;> simp [shift]
  rw [z] at h
  simpa only [Int.zero_add] using h

def nominal (s : Triple) : List Triple → Triple
  | [] => s
  | u :: us => nominal (advance s u) us

def subtractB (s : Triple) (q : Int) : Triple := ⟨s.a, s.b - 2*q, s.c⟩

theorem nominalShift (s : Triple) (q : Int) (us : List Triple) :
    nominal (subtractB s q) us = subtractB (nominal s us) q := by
  induction us generalizing s with
  | nil => rfl
  | cons u us ih =>
    have h : advance (subtractB s q) u = subtractB (advance s u) q := by
      simp [advance, subtractB]
      omega
    rw [nominal, nominal, h, ih]

theorem followEnd (s : Triple) (us : List Triple) (f : Int → Int) :
    finish follow f s us = subtractB (nominal s us) (integrated f s us) := by
  induction us generalizing s with
  | nil => simp [finish, nominal, integrated, subtractB]
  | cons u us ih =>
    have h : act follow (f (gap s)) s u = subtractB (advance s u) (f (gap s)) := rfl
    rw [finish, integrated, ih, h, nominalShift, nominal]
    simp [subtractB]
    omega

/-- If the locked gap is 200 and the isolated excess is 24, each
    contact contributes 12 marks, assuming only f(200)=12. -/
theorem lock (f : Int → Int) (hf : f 200 = 12) (s : Triple) (hs : gap s = 200)
    (u : Triple) (hu : gap u = 24) (n : Nat) :
    integrated f s (List.replicate n u) = 12 * (n : Int) := by
  induction n generalizing s with
  | zero => simp [integrated]
  | succ n ih =>
    rw [List.replicate_succ, integrated]
    have h : gap (act follow (f (gap s)) s u) = 200 := by
      rw [gapStep, hs, hu, hf]
      decide
    rw [ih _ h, hs, hf]
    omega

theorem hundred (f : Int → Int) (hf : f 200 = 12) (s : Triple) (hs : gap s = 200)
    (u : Triple) (hu : gap u = 24) :
    integrated f s (List.replicate 100 u) = 1200 := by
  rw [lock f hf s hs u hu 100]
  decide

def good (e : Int) : Prop := -6 ≤ e ∧ e ≤ 6
def ok (e : Int) : Prop := -12 ≤ e ∧ e ≤ 12
def fPass (R : Int) : Prop := ok R
def sPass (D R : Int) : Prop := -24 ≤ 2*R-D ∧ 2*R-D ≤ 24
def response (m : Law) (J : Int) : Int :=
  match m with
  | follow => 0
  | share => J
  | drag => 0

def meters (nominal observed e : Triple) : Int × Int :=
  (gap nominal - gap observed + e.a - e.b,
   observed.a - observed.c - (nominal.a - nominal.c) + e.a - e.c)

theorem meterFormula (m : Law) (J : Int) (n e : Triple) :
    meters n (shift m J ⟨n.a, n.b - 2*J, n.c⟩) e =
       (2*J + e.a - e.b, response m J + e.a - e.c) := by
  cases m <;> simp [meters, shift, gap, response] <;> omega

theorem endMeters (m : Law) (f : Int → Int) (s e tail : Triple) (us : List Triple) :
    meters (advance (nominal s us) tail) (advance (finish m f s us) tail) e =
      (2*(integrated f s us) + e.a - e.b, response m (integrated f s us) + e.a - e.c) := by
  rw [terminalShift, followEnd]
  cases m <;> simp [advance, meters, subtractB, shift, gap, response] <;> omega

theorem dragAlias (J : Int) (n s e : Triple) :
    meters n (shift drag J s) e = meters n s e := by
  simp [meters, shift, gap]
  omega

theorem retained (J a b c : Int) (ha : good a) (hb : good b) (hc : good c) :
    fPass (a-c) ∧ sPass (2*J+a-b) (J+a-c) := by
  unfold fPass ok sPass
  unfold good at *
  omega

theorem separated (J a b c : Int) (ha : good a) (hb : good b) (hc : good c)
    (large : J < -24 ∨ 24 < J) :
    ¬ sPass (2*J+a-b) (a-c) ∧ ¬ fPass (J+a-c) := by
  unfold fPass ok sPass
  unfold good at *
  omega

/-- Both differences contain the same A error. -/
theorem jointErrors (u v : Int) :
    (∃ a b c : Int, good a ∧ good b ∧ good c ∧ a-b=u ∧ a-c=v) ↔
    ok u ∧ ok v ∧ ok (u-v) := by
  unfold good ok
  constructor
  · rintro ⟨a, b, c, h⟩
    omega
  · intro h
    let a := min 6 (min (6+u) (6+v))
    refine ⟨a, a-u, a-v, ?_⟩
    unfold a
    omega

/-- Different admissible zeros in the two descriptions are permitted.
    For a fixed common J the criterion for an overlap is sharp. -/
theorem sharp (J : Int) :
    (∃ a b c d e f : Int, good a ∧ good b ∧ good c ∧ good d ∧ good e ∧ good f ∧
      2*J+a-b = 2*J+d-e ∧ a-c = J+d-f) ↔ -24 ≤ J ∧ J ≤ 24 := by
  unfold good
  constructor
  · rintro ⟨a,b,c,d,e,f,h⟩
    omega
  · intro h
    let x := J / 2
    let y := x-J
    have h1 : ok x ∧ ok x ∧ ok (x-x) := by
      unfold ok x
      omega
    have h2 : ok y ∧ ok y ∧ ok (y-y) := by
      unfold ok y x
      omega
    obtain ⟨a,_,c,h3⟩ := (jointErrors x x).mpr h1
    obtain ⟨d,_,f,h4⟩ := (jointErrors y y).mpr h2
    unfold good at h3 h4
    refine ⟨a,a,c,d,d,f,?_⟩
    unfold y at h4
    omega

def heat (n s : Triple) (extra : Int) : Int :=
  n.a + n.b + n.c - (s.a + s.b + s.c) + extra

theorem heatSigns (n : Triple) (J : Int) :
    heat n (subtractB n J) 0 = 2*J ∧
    heat n (shift share J (subtractB n J)) 0 = 0 ∧
    heat n (shift drag J (subtractB n J)) 0 = -J := by
  simp [heat, shift, subtractB]
  omega

theorem hiddenLoad (n e : Triple) (J : Int) :
    meters n (shift drag J (subtractB n J)) e = meters n (subtractB n J) e ∧
    heat n (shift drag J (subtractB n J)) (3*J) = heat n (subtractB n J) 0 := by
  refine ⟨dragAlias _ _ _ _, ?_⟩
  simp [heat, shift, subtractB]
  omega

theorem loadRange (j : Int) (lo : -24 ≤ j) (hi : j ≤ 24) :
    28 ≤ 100+3*j ∧ 100+3*j ≤ 172 := by
  omega

end Pull
