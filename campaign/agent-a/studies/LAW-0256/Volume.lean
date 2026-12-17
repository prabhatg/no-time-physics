import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
namespace Volume

theorem traceIdentity (y p d g grad : ℝ) :
  4*(1-y^4)^2-32*p^2+32*grad =
  4*(1-y^8)-16*(2*p^2+2*y*(d+y^3*(1-y^4)/4-g*p)-2*y*d-2*grad)
    -32*g*y*p := by ring
theorem summarize (e k u d : ℝ) (h : e=k+u+d) :
    4*u+2*d-2*k=2*e+2*u-4*k := by linarith
theorem tentFTC (a m b left right c : ℝ)
    (f : left=c-(m-a)) (g : right= -(c-(b-m))) :
    4*(left+right)=4*(a-2*m+b) := by linarith
theorem tentError (a m b h : ℝ) (u : 0≤a ∧ a≤h)
    (v : 0≤m ∧ m≤h) (w : 0≤b ∧ b≤h) :
    -32*h ≤ 16*(a-2*m+b) ∧ 16*(a-2*m+b) ≤ 32*h := by
  rcases u with ⟨i,j⟩
  rcases v with ⟨k,l⟩
  rcases w with ⟨r,s⟩
  constructor <;> linarith

-- On [0,T], R=(t-T/2)^2 has range [0,T²/4].
-- P and N are positive and negative parts of the second derivative measure.
-- Apply integration by parts twice to obtain moment.
theorem minimal (T p n pr nr : ℝ) (mass : p=n) (moment : pr-nr=2)
    (cap : pr ≤ p*(T^2/4)) (lower : 0 ≤ nr) :
    8 ≤ n*T^2 ∧ 8 ≤ p*T^2 := by constructor <;> nlinarith [congrArg (fun x => x*T^2) mass]

theorem tentAttains (T : ℝ) (h : T ≠ 0) :
    (4/T^2 + 4/T^2)*(T^2/4) - (8/T^2)*0=2 := by field_simp; ring
theorem accel (e q w : ℝ) (s : e>0) (r : 3*e*w=e-4*q) :
    w > -1/3 ↔ 2*q<e := by
  constructor
  · intro h
    nlinarith
  · intro h
    by_contra c
    have b := le_of_not_gt c
    nlinarith
theorem sufficient (n q e err : ℝ) (b : q≤1-n+err)
    (gate : n>1-e/2+err) : 2*q<e := by linarith

-- Weak Liouville law for any finite survey. Each triple gives the weight,
-- the phase-space pair and the residual from the conditional mean force.
structure Sample where
  y : ℝ
  p : ℝ
  lap : ℝ
  prob : ℝ

def integrate (a : List Sample) (f : Sample → ℝ) : ℝ :=
  (a.map (fun s => s.prob*f s)).sum

theorem addRule (a : List Sample) (f g : Sample → ℝ) :
    integrate a (fun s => f s+g s)=integrate a f+integrate a g := by
  induction a with
  | nil => simp [integrate]
  | cons x xs ih =>
    unfold integrate at *
    simp only [List.map_cons,List.sum_cons]
    rw [ih]
    ring

theorem weakPDF (a : List Sample) (dy dp force L : ℝ → ℝ → ℝ)
    (conditional : ∀ test : ℝ → ℝ → ℝ,
     integrate a (fun s => test s.y s.p*(s.lap-L s.y s.p))=0) :
    integrate a (fun s => dy s.y s.p*s.p+dp s.y s.p*(force s.y s.p+s.lap)) =
    integrate a (fun s => dy s.y s.p*s.p+dp s.y s.p*(force s.y s.p+L s.y s.p)) := by
  let f := fun s : Sample => dy s.y s.p*s.p+dp s.y s.p*(force s.y s.p+L s.y s.p)
  let g := fun s : Sample => dp s.y s.p*(s.lap-L s.y s.p)
  have eq : (fun s : Sample => dy s.y s.p*s.p+dp s.y s.p*(force s.y s.p+s.lap)) =
      (fun s => f s + g s) := by funext s; unfold f g; ring
  rw [eq,addRule]
  have z : integrate a g=0 := conditional dp
  rw [z,add_zero]

theorem shellClosure (k y mean lap : ℝ) (h : lap= -k^2*(y-mean)) :
    lap+k^2*(y-mean)=0 := by linarith
theorem restore (p y m k f : ℝ) :
    32*p*(f-k*(y-m))-32*f*p+32*k*(y-m)*p=0 := by ring

-- y=a cos(x+sin(mv)/m), zero initial momentum.
theorem twistLap (y a h r k : ℝ) :
  (-y*(1+h^2)+a*k*r)^2 =
  y^2*(1+2*h^2+h^4)-2*y*a*k*r*(1+h^2)+a^2*k^2*r^2 := by ring
theorem curvaturePower (a k : ℝ) :
   a^2/2*(1+2*(1/2:ℝ)+3/8)+a^2*k^2/2*(1/2)=a^2*(19/16+k^2/4) := by ring
def traceSecond (L C F : ℝ) := -64*(C+F)-128*(L+2*C+F)
theorem matchedFailure (a k j c f : ℝ) :
    traceSecond (a^2*(19/16+k^2/4)) c f - traceSecond (a^2*(19/16+j^2/4)) c f =
    -32*a^2*(k^2-j^2) := by unfold traceSecond; ring
theorem mismatch (a : ℝ) (h : 0<a) (c f : ℝ) :
    traceSecond (a^2*(19/16+4/4)) c f < traceSecond (a^2*(19/16+1/4)) c f := by
  unfold traceSecond
  nlinarith [sq_pos_of_pos h]
theorem minimax (x y guess err : ℝ) (g : y-x>2*err)
    (s : guess-x ≤ err) : y-guess>err := by linarith
theorem growth (u a k : ℝ) (h : u≤a+k*u) :
    (1-k)*u≤a := by nlinarith
theorem shift (a b x y : ℝ) (h : a*b=1) :
    (a*x)^2*(b*y)^2=x^2*y^2 := by linear_combination x^2*y^2*(a*b+1)*h
#print axioms traceIdentity
#print axioms summarize
#print axioms tentFTC
#print axioms tentError
#print axioms minimal
#print axioms tentAttains
#print axioms accel
#print axioms sufficient
#print axioms addRule
#print axioms weakPDF
#print axioms shellClosure
#print axioms restore
#print axioms twistLap
#print axioms curvaturePower
#print axioms matchedFailure
#print axioms mismatch
#print axioms minimax
#print axioms growth
#print axioms shift
end Volume
