import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
namespace Echo

structure Link where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ
  unit : a*d-b*c=1

abbrev Ray := ℝ × ℝ
noncomputable def W (p q : Ray) := p.1*q.2-p.2*q.1
noncomputable def shift (m : Link) (p : Ray) : Ray :=
  (m.a*p.1+m.b*p.2,m.c*p.1+m.d*p.2)
noncomputable def path (l : List Link) (p : Ray) := l.foldl (fun z m => shift m z) p

theorem wedge (m : Link) (p q : Ray) : W (shift m p) (shift m q)=W p q := by
  calc
    _ = (m.a*m.d-m.b*m.c)*W p q := by unfold W shift; simp only; ring
    _ = _ := by rw [m.unit,one_mul]

theorem chain (l : List Link) (p q : Ray) : W (path l p) (path l q)=W p q := by
  induction l generalizing p q with
  | nil => rfl
  | cons h t ih =>
    change W (path t (shift h p)) (path t (shift h q))=_
    rw [ih, wedge]

noncomputable def cross (p q r s : Ray) := W p r * W q s / (W p s * W q r)
theorem invariant (l : List Link) (p q r s : Ray) :
    cross (path l p) (path l q) (path l r) (path l s)=cross p q r s := by
  unfold cross; rw [chain,chain,chain,chain]

theorem projective (i j k l a b c d : ℝ) (hi : i≠0) (hj : j≠0)
    (hk : k≠0) (hl : l≠0) (hc : c≠0) (hd : d≠0) :
    (i*k*a)*(j*l*b)/((i*l*c)*(j*k*d))=a*b/(c*d) := by
  field_simp
  ring

theorem traceFree (a b c x y u v : ℝ) :
    (a*x+b*y)*v+x*(c*u-a*v)-(c*x-a*y)*u-y*(a*u+b*v)=0 := by ring

theorem riccati (a b x y : ℝ) :
    2*((-b*x/2+a*y/2)*y-x*(-a*x/2+b*y/2))=a*(x^2+y^2)-b*(2*x*y) := by ring

theorem spectrum (a b c d x y : ℝ) (h : x^2+y^2=1) :
    (a*x+b*y)^2+(c*x+d*y)^2 =
    (a^2+b^2+c^2+d^2)/2 + (b^2+d^2-a^2-c^2)/2*(y^2-x^2) +
      (a*b+c*d)*(2*x*y) := by
  linear_combination ((a^2+b^2+c^2+d^2)/2) * h

theorem normLaw (m : Link) :
    ((m.a^2+m.b^2+m.c^2+m.d^2)/2)^2-((m.b^2+m.d^2-m.a^2-m.c^2)/2)^2-
      (m.a*m.b+m.c*m.d)^2=1 := by
  calc
    _ = (m.a*m.d-m.b*m.c)^2 := by ring
    _ = 1 := by rw [m.unit];ring

theorem scale (r k w : ℝ) (hk : k≠0) : (k*r)*(w/k)=r*w := by field_simp; ring
theorem collision (a b c d : ℝ) (h : a*d-b*c=1) (x y : ℝ)
    (eq : (a*x+b)*(c*y+d)=(a*y+b)*(c*x+d)) : x=y := by
  have g : (a*d-b*c)*(x-y)=0 := by linear_combination eq
  rw [h,one_mul] at g
  exact sub_eq_zero.mp g
end Echo
#print axioms Echo.wedge
#print axioms Echo.chain
#print axioms Echo.invariant
#print axioms Echo.projective
#print axioms Echo.traceFree
#print axioms Echo.riccati
#print axioms Echo.spectrum
#print axioms Echo.normLaw
#print axioms Echo.scale
#print axioms Echo.collision
