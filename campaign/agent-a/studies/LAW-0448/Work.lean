import Mathlib

namespace L448

theorem flux (A B a b : ℝ) (p : A - B = a - b) :
    A + b = a + B ∧ 2*(A+b) = A+B+a+b := by constructor <;> linarith

theorem face (A B a b C D c d : ℝ) (p : A - B = a - b) (q : C - D = c - d) :
    (a-d)-(C-B) = (A+b)-(C+d) := by linarith

theorem stream (a b l r : ℝ) :
    (l+r)-(a+b)+(a-r)-(l-b) = 0 := by ring

theorem filtered (t x f e j s : ℝ) (h : t*e=x*j) (g : t*j=x*s) :
    t*(f^2*e)=f*x*(f*j) ∧ t*(f*j)=f*x*s := by
  constructor
  · linear_combination f^2*h
  · linear_combination f*g

theorem virial (x v : ℝ) :
    (x+v)^2+(x-v)^2-2*x^2 = 2*v^2 := by ring

theorem spread (w u r d : ℝ) (h : 2*r ≤ w) (g : d=w-2*u) :
    2*(r-u) ≤ d := by linarith

theorem inductionStep (a b c l m k : ℝ) (n : ℕ)
    (ab : b-a ≥ m + 2*n*k)
    (bc : c-2*b+a ≥ 2*k)
    (w : b ≥ l+((n:ℝ)+1)*m+((n:ℝ)+1)*n*k) :
    c-b ≥ m+2*((n:ℝ)+1)*k ∧
    c ≥ l+((n:ℝ)+2)*m+((n:ℝ)+2)*((n:ℝ)+1)*k := by
  constructor <;> linarith

theorem noCycle (a b c : ℝ) (h : c-2*b+a > 0) (p : b ≥ a) : c > b := by linarith

theorem kinetic (a b c d : ℝ) (h : a+b=0) (i : b+c=0) (j : c+d=0) :
    b = -a ∧ c = a ∧ d = -a := by constructor <;> [linarith; constructor <;> linarith]

theorem pureTensor (a b : ℝ) (static : a+b=1) (traceFree : 2*a+4*b=0) :
    a=2 ∧ b = -1 := by constructor <;> linarith

theorem residue (l x y p q r : ℝ) :
    2*(l^2-2*(l^2+x^2+y^2)+(l^2+2*x^2+2*y^2+p^2+q^2+2*r^2))-
    (-l+l+p+q)^2 = (p-q)^2+4*r^2 := by ring

theorem scalarRival (s : ℝ) : (2-s)+(s-1)=1 ∧
    2*(2-s)+4*(s-1)=2*s := by constructor <;> ring

theorem cfl (x a : ℝ) (pos : 0<a) (bound : a*x ≤ 1) :
    27*a*(x*(1-a*x)^2) ≤ 4 := by
  have g := mul_nonneg (sq_nonneg (3*a*x-1)) (show 0 ≤ 4-3*a*x by linarith)
  linarith

theorem freeEnergy (a b c k : ℝ) (rec : c=(2-k)*b-a) :
    (c-b)^2+k*c*b=(b-a)^2+k*b*a := by rw [rec]; ring

theorem work (a b c k f : ℝ) (rec : c=(2-k)*b-a+f) :
    (c-b)^2+k*c*b-((b-a)^2+k*b*a)=f*(c-a) := by rw [rec]; ring

theorem quarter (a b c d e f F : ℝ) (h : c= -a) (i : d= -b-F)
    (j : e= -c) (l : f= -d+F) : e=a ∧ f=b+2*F := by constructor <;> linarith

theorem lift (r t : ℝ) (h : 16*t-16*r=2) : t-r=1/8 := by linarith

theorem support (x p : ℝ) (h : 1/8 ≤ x^2*p) (xp : 0<x) :
    1/(8*x^2) ≤ p := by
  apply (div_le_iff₀ (by positivity : (0:ℝ)<8*x^2)).mpr
  linarith

theorem margin (bias sd : ℝ) (b : bias ≤ 1/20) (s : sd ≤ 1/4) :
    1/8+bias+5*(sd/4) < 1/2 ∧ 1-bias-5*(sd/4)>1/2 := by constructor <;> linarith

end L448

#print axioms L448.flux
#print axioms L448.face
#print axioms L448.stream
#print axioms L448.filtered
#print axioms L448.virial
#print axioms L448.spread
#print axioms L448.inductionStep
#print axioms L448.noCycle
#print axioms L448.kinetic
#print axioms L448.pureTensor
#print axioms L448.residue
#print axioms L448.scalarRival
#print axioms L448.cfl
#print axioms L448.freeEnergy
#print axioms L448.work
#print axioms L448.quarter
#print axioms L448.lift
#print axioms L448.support
#print axioms L448.margin
