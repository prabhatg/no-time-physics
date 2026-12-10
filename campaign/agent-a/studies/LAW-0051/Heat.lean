import Std

/- LAW-0051. All energies are integers. Predictions are stored as
   twenty times a signed count, avoiding truncation in division. -/
namespace Heat

def signed (n h d r : Int) : Int := n + h - d - 2*r
def available (n e : Int) : Int := 20*n - e
def bath (d r p : Int) : Int := 20*d + 4*(r+p)
def outlet (d m : Int) : Int := 20*(d-m)
def work (n h d r p : Int) : Int :=
  20*(n+h-d-r-p) + 16*(r+p)

def gross20 (energy total : Int) : Int := energy - total
def predict20 (energy total separate : Int) : Int :=
  energy - separate - 10*(total-separate)

theorem conservation (n h d r p : Int) :
    work n h d r p + bath d r p = 20*(n+h) := by
  unfold work bath
  omega

theorem grossResidual (n h d r p e : Int) :
    20*signed n h d r - gross20 (available n e) (bath d r p) =
      20*h + e - 36*r + 4*p := by
  unfold signed gross20 available bath
  omega

theorem separateResidual (n h d r p m e : Int) :
    20*signed n h d r - predict20 (available n e) (bath d r p) (outlet d m) =
      20*h + e + 40*p + 180*m := by
  unfold signed predict20 available bath outlet
  omega

def withinThree (estimate20 actual : Int) : Prop :=
  -60 ≤ 20*actual - estimate20 ∧ 20*actual - estimate20 ≤ 60

theorem boundedDrift (n d r e : Int) (lo : -60 ≤ e) (hi : e ≤ 60) :
    withinThree (predict20 (available n e) (bath d r 0) (outlet d 0))
      (signed n 0 d r) := by
  unfold withinThree
  rw [separateResidual]
  omega

theorem extraTwelve :
    signed 3015 0 3 0 - signed 3000 0 0 0 = 12 ∧
    predict20 (available 3015 0) (bath 3 0 0) (outlet 3 0) -
    predict20 (available 3000 0) (bath 0 0 0) (outlet 0 0) = 240 := by
  decide

theorem bandsApart (e f : Int) (hi : e ≤ 60) (lo : -60 ≤ f) :
    120 ≤ predict20 (available 3015 e) (bath 3 0 0) (outlet 3 0) -
      predict20 (available 3000 f) (bath 0 0 0) (outlet 0 0) := by
  unfold predict20 available bath outlet
  omega

theorem grossAlias (n e : Int) :
    gross20 (available n e) (bath 1 0 0) = gross20 (available n e) (bath 0 5 0) ∧
    bath 1 0 0 = bath 0 5 0 ∧ work n 0 1 0 0 = work n 0 0 5 0 ∧
    outlet 1 0 ≠ outlet 0 0 ∧ signed n 0 1 0 - signed n 0 0 5 = 9 := by
  unfold gross20 bath work outlet signed
  omega

def readings (n d r p m e : Int) : Int × Int × Int × Int :=
  (available n e, bath d r p, outlet d m, work n 0 d r p)

theorem redirectedAlias (n e : Int) :
    readings n 1 0 0 1 e = readings n 0 5 0 0 e ∧
    signed n 0 1 0 - signed n 0 0 5 = 9 := by
  simp [readings, available, bath, outlet, work, signed]
  omega

theorem frictionAlias (n d k e : Int) :
    readings n d k 0 0 e = readings n d 0 k 0 e ∧
    signed n 0 d 0 - signed n 0 d k = 2*k := by
  simp [readings, available, bath, outlet, work, signed]
  omega

theorem noCommonForecast (n d k estimate20 : Int) (many : 4 ≤ k) :
    ¬(withinThree estimate20 (signed n 0 d 0) ∧
      withinThree estimate20 (signed n 0 d k)) := by
  unfold withinThree signed
  omega

theorem midpointForecast (n d k r : Int) (lo : 0 ≤ r) (hi : r ≤ k) (few : k ≤ 3) :
    withinThree (20*(n-d-k)) (signed n 0 d r) := by
  unfold withinThree signed
  omega

theorem fiveStepWitness (e : Int) :
    readings 3000 0 5 0 0 e = readings 3000 0 0 5 0 e ∧
    signed 3000 0 0 0 - signed 3000 0 0 5 = 10 := by
  exact frictionAlias 3000 0 5 e

end Heat
