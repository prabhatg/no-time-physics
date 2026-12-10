import Std

/- LAW-0050. Y only. All amounts are integers in ticks or energy units.
   Storage and heat are cumulative at the stated contact. -/
namespace Contact

structure Allocation where
  material : Int
  reader : Int
  heat : Int

structure Reading where
  deficit : Int
  meter : Int

structure Trace where
  mid : Reading
  final : Reading

def observe (inclusive : Bool) (mark zero : Int) (a : Allocation) : Reading :=
  ⟨a.material + a.reader + a.heat + mark,
    20 * (a.material + if inclusive then a.reader else 0) + zero⟩

def trace (inclusive : Bool) (mark zero : Int) (m f : Allocation) : Trace :=
  ⟨observe inclusive mark zero m, observe inclusive mark zero f⟩

def split (p q zero : Int) : Trace :=
  trace true 0 zero ⟨p, 0, 0⟩ ⟨p+q, 0, 0⟩

theorem budget (legs : Int) (a : Allocation) (h : a.material + a.reader + a.heat ≤ 3000 * legs) :
    let advanced := 3000 * legs - (a.material + a.reader + a.heat)
    0 ≤ advanced ∧
    20 * advanced + 20 * a.material + 20 * a.reader + 20 * a.heat = 60000 * legs := by
  dsimp
  omega

theorem endpoint (p q zero : Int) (total : p + q = 30) :
    (split p q zero).final = ⟨30, 600 + zero⟩ := by
  simp [split, trace, observe, total]

theorem matchedEndpoint (zero : Int) :
    (split 15 15 zero).final = (split 0 30 zero).final :=
  (endpoint 15 15 zero rfl).trans (endpoint 0 30 zero rfl).symm

theorem midDeficit (p q zero : Int) : (split p q zero).mid.deficit = p := by
  simp [split, trace, observe]

theorem midDifference (zero : Int) :
    (split 15 15 zero).mid.meter - (split 0 30 zero).mid.meter = 300 := by
  simp [split, trace, observe]

def difference (t : Trace) : Int := t.final.meter - t.mid.meter

theorem recoverSplit (p q u w e f : Int) (first : p + q = 30) (second : u + w = 30)
    (agree : difference (split p q e) = difference (split u w f)) : p = u ∧ q = w := by
  simp [difference, split, trace, observe] at agree
  omega

def materialPulse (inclusive : Bool) (e : Int) : Trace :=
  trace inclusive 0 e ⟨15,0,0⟩ ⟨0,0,0⟩

def readerPulse (inclusive : Bool) (e : Int) : Trace :=
  trace inclusive 0 e ⟨0,15,0⟩ ⟨0,0,0⟩

theorem inclusiveTie (e : Int) : materialPulse true e = readerPulse true e := by
  simp [materialPulse, readerPulse, trace, observe]

theorem boundedSeparation (e f : Int) (lo : -30 ≤ e) (hi : f ≤ 30) :
    240 ≤ (materialPulse false e).mid.meter - (readerPulse false f).mid.meter := by
  simp [materialPulse, readerPulse, trace, observe]
  omega

theorem excludeReader (e f : Int) :
    difference (materialPulse false e) ≠ difference (readerPulse false f) := by
  simp [difference, materialPulse, readerPulse, trace, observe]
  omega

def markError (inclusive : Bool) (e : Int) : Trace :=
  trace inclusive 3 e ⟨0,0,0⟩ ⟨0,0,0⟩
def retained (inclusive : Bool) (e : Int) : Trace :=
  trace inclusive 0 e ⟨3,0,0⟩ ⟨3,0,0⟩
def dissipated (inclusive : Bool) (e : Int) : Trace :=
  trace inclusive 0 e ⟨0,0,3⟩ ⟨0,0,3⟩

theorem touching (inc : Bool) : markError inc 30 = retained inc (-30) := by
  cases inc <;> rfl

theorem onlyTouch (inc : Bool) (e f : Int) (upper : e ≤ 30) (lower : -30 ≤ f)
    (same : markError inc e = retained inc f) : e = 30 ∧ f = -30 := by
  have equalMeter := congrArg (fun t : Trace => t.mid.meter) same
  simp [markError, retained, trace, observe] at equalMeter
  omega

theorem heatTie (inc : Bool) (e : Int) : markError inc e = dissipated inc e := by
  cases inc <;> rfl

end Contact
