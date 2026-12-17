import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
namespace Cone
def X := [0,1,4,6]
def Y := [0,1,3,7]
def pairs (l : List Nat) (k : Nat) :=
  (l.filter (fun i => l.contains ((i+k)%12))).length
def triple (l : List Nat) :=
  (l.filter (fun i => l.contains ((i+1)%12) && l.contains ((i+3)%12))).length
theorem pairMatch : (List.range 12).map (pairs X) = (List.range 12).map (pairs Y) := by decide
theorem tripleSplit : triple X = 0 ∧ triple Y = 1 := by decide

abbrev Obs := List Nat → ℝ
def delta (i : Nat) (f : Obs) : Obs := fun s => f (i::s) - f s
def expand (f : Obs) : List Nat → ℝ
  | [] => f []
  | i::s => expand f s + expand (delta i f) s
theorem reconstruction (s : List Nat) (f : Obs) : expand f s = f s := by
  induction s generalizing f with
  | nil => rfl
  | cons i s ih => rw [expand, ih, ih]; simp [delta]
theorem commute (i j : Nat) (f : Obs)
    (h : ∀ s, f (i::j::s) = f (j::i::s)) : delta i (delta j f) = delta j (delta i f) := by
  funext s
  simp only [delta, h]
  ring
theorem outside (i : Nat) (f : Obs) (h : ∀ s, f (i::s) = f s) :
    delta i f = fun _ => 0 := by funext s; simp [delta,h]
theorem inheritZero (i : Nat) : delta i (fun _ => 0) = fun _ => 0 := by
  funext s; simp [delta]
theorem response (u k e d : ℝ) (h : e=k+d+u) :
    4*u+2*d-2*k=2*e+2*u-4*k := by linarith
theorem force (y : ℝ) : -8*y^3*(1-y^4) = -32*(y^3*(1-y^4)/4) := by ring
theorem derivatives (y : ℝ) (a : 0 ≤ y) (b : y^4 ≤ 1/625) :
    0 ≤ y^3*(1-y^4)/4 ∧ 0 ≤ y^2*(3-7*y^4)/4 ∧
    y ≤ y*(6-42*y^4)/4 ∧ 0 ≤ (6-210*y^4)/4 := by
  refine ⟨?_,?_,?_,?_⟩
  · have : 0 ≤ 1-y^4 := by linarith
    positivity
  · have : 0 ≤ 3-7*y^4 := by linarith
    positivity
  · nlinarith [mul_le_mul_of_nonneg_left b a]
  · linarith
theorem bootstrap : (3:ℝ)/2*(9/10)*(1/10)*(121/100) + (24/5)^2*(1/5)^3/8 < 1/5 := by norm_num
theorem kinetic (p r a b c d e f : ℝ)
    (h : 0 ≤ p*r) (i : 0 ≤ a*b) (j : 0 ≤ c*d) (k : 0 ≤ e*f) :
    0 ≤ 32*(p*r+a*b+c*d+e*f) := by linarith
theorem strictTrace (u k t p v : ℝ) (h : t=2*u-4*k) (j : 3*p= -t)
    (r : u ≤ -(48*v)/180) (s : 0 ≤ k) :
    t ≤ -(96*v)/180 ∧ 32*v/180 ≤ p := by constructor <;> linarith
theorem ambiguity (a b p r : ℝ) (l : p-a ≤ r) (u : b-p ≤ r) : b-a ≤ 2*r := by linarith
theorem impulse (e a b : ℝ) (h : a ≥ 0) (j : b ≥ 96*e/180) :
    a+b/10 ≥ 96*e/1800 := by linarith
theorem band (x y a b r : ℝ) (h : a^2+b^2 ≤ r^2) (k : 0 ≤ r)
    (s : x^2+y^2 = 1) : (x+a)^2+(y+b)^2 ≤ (1+r)^2 := by
  have t : (x*a+y*b)^2 ≤ r^2 := by
    nlinarith [sq_nonneg (x*b-y*a),congrArg (fun z : ℝ => z*(a^2+b^2)) s]
  nlinarith [sq_nonneg (x*a+y*b-r)]
theorem identicalScale (x y a : ℝ) : (a*x)*y = (a*y)*x := by ring
theorem energyDerivative (r v u f h a : ℝ)
    (e : r*a = -3*h*v^2+f*v) (h0 : 0 ≤ h) (p : 0 < r)
    (norm : r^2=v^2+2*u) (pot : 0 ≤ u) :
    -3*h*r-|f| ≤ a ∧ a ≤ |f| := by
  have z : |v| ≤ r := by nlinarith [sq_abs v]
  have k := mul_le_mul_of_nonneg_left z (abs_nonneg f)
  rw [← abs_mul] at k
  have s := abs_le.mp k
  have j : 0 ≤ h*v^2 := by positivity
  have b : h*v^2 ≤ h*r^2 := mul_le_mul_of_nonneg_left (by linarith) h0
  constructor <;> apply le_of_mul_le_mul_left _ p <;> linarith
theorem pressureFromSource (e t p j L : ℝ) (eq : 3*p=e-t)
    (integral : j=4*L-t) : 3*p=e-4*L+j := by linarith
theorem parityFlip (a b : ℝ) : (a-b)/2- (b-a)/2 = a-b := by ring
theorem fluxBalance (s r : ℝ) (h : s= -r) :
    s+r/2+r/2=0 ∧ r/2-r/2=0 := by constructor <;> linarith
theorem outgoingTrace (s r : ℝ) :
    s+r - (-s-s+r)=3*s := by ring
theorem oscillator (u v c s : ℝ) (h : c^2+s^2=1) :
    (c*u-s*v)^2+(s*u+c*v)^2=u^2+v^2 := by
  linear_combination (u^2+v^2)*h
theorem variation (a b u v h : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (s : a+b = 1) (p : u ≤ h) (q : v ≤ h) : a*u+b*v ≤ h := by
  have he : (a+b)*h = 1*h := congrArg (fun z : ℝ => z*h) s
  linarith [mul_le_mul_of_nonneg_left p ha,mul_le_mul_of_nonneg_left q hb]
theorem jump (m j : ℝ) (h : m ≠ 0) :
    2*m*(j/(2*m))=j ∧ m*(j/(2*m))^2=j^2/(4*m) := by
  constructor <;> field_simp
  ring
theorem sheetFraction (s m b M : ℝ) (h : b^2=1/6) (p : m ≠ 0)
    (q : M ≠ 0) : (3*b*s/M)^2/(4*m)=s*(3*s/(8*m*M^2)) := by
  field_simp
  linear_combination 72*s^2*m*M^2*h
#print axioms pairMatch
#print axioms tripleSplit
#print axioms reconstruction
#print axioms commute
#print axioms outside
#print axioms inheritZero
#print axioms response
#print axioms force
#print axioms derivatives
#print axioms bootstrap
#print axioms kinetic
#print axioms strictTrace
#print axioms ambiguity
#print axioms impulse
#print axioms band
#print axioms identicalScale
#print axioms energyDerivative
#print axioms pressureFromSource
#print axioms parityFlip
#print axioms fluxBalance
#print axioms outgoingTrace
#print axioms oscillator
#print axioms variation
#print axioms jump
#print axioms sheetFraction
end Cone
