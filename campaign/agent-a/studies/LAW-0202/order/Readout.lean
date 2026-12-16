import Std
namespace Readout

-- Negative log click probabilities in common units. a,b are per-mode
-- efficiency costs. s,t can be arbitrary common losses in the two gates.
theorem doubleRatio (a b s t x : Int) :
    ((a+t+2*x)-(b+t))-((a+s+x)-(b+s)) = x := by omega

-- Two squared relativistic relations with transports at j=1 and j=2.
theorem eliminate (u v x y : Int)
    (p : x*x+2*u*x=v) (q : y*y+2*u*y=4*v) :
    y*y-4*(x*x)=2*u*(4*x-y) := by
  rw [Int.mul_sub, show 2*u*(4*x) = 4*(2*u*x) by
    rw [Int.mul_left_comm]]
  omega

-- Every four-dimensional passing allocation needs three moving events,
-- then eight stationary events. 4*9^4 = 26244.
theorem floor4 (s m e : Nat) (r : 0<e)
    (l : 26244*e≤10000*m) (t : 26244*m≤10000*s) :
    3≤m ∧ 8≤s := by omega

-- A one-step loss in the weighted sum of square root probabilities
-- along histories, when normalized root weights coincide with the
-- common grid and the conditional losses are bounded by b.
theorem nextStep (g b prev now : Int) (pos : 0<g) (loss : 0≤b)
    (unit : prev≤g) (h : (g-b)*prev ≤ g*now) : prev-b≤now := by
  have w := Int.mul_le_mul_of_nonneg_left unit loss
  apply Int.le_of_mul_le_mul_left _ pos
  rw [Int.sub_mul] at h
  rw [Int.mul_sub,Int.mul_comm g b]
  omega

theorem adaptive (F : Nat → Int) (grid loss : Int)
    (p : 0<grid) (b : 0≤loss) (root : F 0 = grid)
    (unit : ∀ n, F n ≤ grid)
    (step : ∀ n, (grid-loss)*F n ≤ grid*F (n+1)) (n : Nat) :
    grid-(n:Int)*loss ≤ F n := by
  induction n with
  | zero => simp [root]
  | succ n ih =>
    have d:=nextStep grid loss (F n) (F (n+1)) p b (unit n) (step n)
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

def absI (x : Int) := if x≥0 then x else -x

theorem nn (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (show 0≤ -x by omega) (show 0≤ -x by omega)
    simpa only [Int.neg_mul_neg] using this

theorem variation (a b : Int) :
    4*absI (a*a-b*b) ≤ 5*(a*a+b*b)-6*(a*b) := by
  have s:=nn (a-(b+b+b))
  have t:=nn (b-(a+a+a))
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_add,Int.add_mul,Int.mul_comm b a] at s t
  unfold absI
  split <;> omega

def delta (p : Int × Int) := absI (p.1*p.1-p.2*p.2)
def wt (p : Int × Int) := p.1*p.1+p.2*p.2
def aff (p : Int × Int) := p.1*p.2

theorem total (l : List (Int × Int)) :
    4*(l.map delta).sum ≤ 5*(l.map wt).sum - 6*(l.map aff).sum := by
  induction l with
  | nil => simp
  | cons p l ih =>
    have h : 4*delta p ≤ 5*wt p - 6*aff p := variation p.1 p.2
    simp only [List.map_cons,List.sum_cons]
    omega

theorem miss (l : List (Int × Int)) (g : Int) (unit : (l.map wt).sum = 2*g)
    (overlap : g≤2*(l.map aff).sum) :
    4*(l.map delta).sum ≤ 7*g := by
  have := total l
  omega
#print axioms doubleRatio
#print axioms eliminate
#print axioms floor4
#print axioms adaptive
#print axioms miss
end Readout
