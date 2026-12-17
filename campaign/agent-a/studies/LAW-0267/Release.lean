import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Release
-- Static pairing and normalization
theorem staticPair (x : ℝ) : x^2+x^2-2*x^2=0 := by ring
theorem measure (w x y : ℝ) (h : w*x=1) : w*(x*y)=y := by rw [← mul_assoc,h,one_mul]

-- Differential polynomials after removing total derivatives
theorem riccati2 (h j : ℝ) : (j+h^2)^2 = j^2+h^4+2*h^2*j := by ring
theorem riccati4 (h j l : ℝ) :
    (l+2*h*j)^2+2*(j+h^2)^3 =
    l^2+10*h^2*j^2+2*h^6+(2*j^3+4*h*j*l)+6*h^4*j := by ring

theorem tangent (x t : ℝ) (h : 0≤x) (ht : 0≤t) :
    0 ≤ 2*x^3-3*t*x^2+t^3 := by
  have id : 2*x^3-3*t*x^2+t^3 = (x-t)^2*(2*x+t) := by ring
  rw [id]
  exact mul_nonneg (sq_nonneg _) (by linarith)

theorem schwarz (x t : ℝ) : 2*t*x^3 ≤ t^2*x^2+x^4 := by
  nlinarith [sq_nonneg (t*x-x^2)]

theorem cutoff (x K : ℝ) (h : 0≤K) (hx : K≤x) : K*x^3≤x^4 := by
  have hx0 : 0≤x := le_trans h hx
  nlinarith [mul_le_mul_of_nonneg_right hx (pow_nonneg hx0 3)]

theorem momentLo (a b c t : ℝ) (h : 0≤2*c-3*t*b+t^3*a)
    (e : b=t^2*a) : t*b≤c := by rw [e] at h ⊢; linarith
theorem momentHi (b c d t : ℝ) (h : 2*t*c≤t^2*b+d)
    (e : d=t^2*b) (p : 0<t) : c≤t*b := by
  rw [e] at h
  exact le_of_mul_le_mul_left (by linarith : t*c≤t*(t*b)) p

-- The half-return is [[a,b],[c,d]]. Reverse velocity for the second half.
theorem mirror (a b c d : ℝ) (h : a*d-b*c=1) :
    d*a+b*c=1+2*b*c ∧ c*b+a*d=1+2*b*c ∧
    (1+2*b*c)^2-(2*b*d)*(2*a*c)=1 := by
  refine ⟨by linarith,by linarith,?_⟩
  linear_combination -4*b*c*h

theorem jump (tr : ℝ) (h : 2 < tr) : 0 < tr^2-4 := by nlinarith

-- Robust even if the matrix varies at every period
def Gate (x y t : ℝ) : Prop := t≤x ∧ 4*t≤y
theorem cone (a b c d x y t : ℝ)
    (ha : 1.46≤a) (hb : 0.22≤b) (hc : 4.95≤c) (hd : 1.46≤d)
    (ht : 0≤t) (g : Gate x y t) :
    Gate (a*x+b*y) (c*x+d*y) (2.3*t) := by
  obtain ⟨u,v⟩:=g
  have hx : 0≤x := by linarith
  have hy : 0≤y := by linarith
  constructor
  · linarith [mul_le_mul_of_nonneg_right ha hx,mul_le_mul_of_nonneg_right hb hy]
  · linarith [mul_le_mul_of_nonneg_right hc hx,mul_le_mul_of_nonneg_right hd hy]

theorem train (x y a b c d : ℕ → ℝ) (h0 : Gate (x 0) (y 0) 1)
    (hx : ∀i,x (i+1)=a i*x i+b i*y i) (hy : ∀i,y (i+1)=c i*x i+d i*y i)
    (h : ∀i,1.46≤a i ∧ 0.22≤b i ∧ 4.95≤c i ∧ 1.46≤d i) (n : ℕ) :
    Gate (x n) (y n) (2.3^n) := by
  induction n with
  | zero => simpa using h0
  | succ i ih =>
    obtain ⟨ha,hb,hc,hd⟩:=h i
    rw [hx,hy,pow_succ']
    exact cone _ _ _ _ _ _ _ ha hb hc hd (by positivity) ih

theorem normGain (x y t : ℝ) (ht : 0≤t) (g : Gate x y t) :
    17*t^2 ≤ x^2+y^2 := by
  obtain ⟨a,b⟩:=g
  nlinarith [sq_nonneg (x-t),sq_nonneg (y-4*t),mul_le_mul_of_nonneg_left a ht,
    mul_le_mul_of_nonneg_left b ht]

-- A two-time canonical commutator bounds endpoint energies even for squeezed input.
theorem uncertain (u v gain : ℝ) (hu : 0≤u) (hv : 0≤v)
    (h : gain^2 ≤ 4*u*v) : gain ≤ u+v := by
  nlinarith [sq_nonneg (u-v)]

theorem endpoints (x y u v gain : ℝ)
    (h : gain ≤ u+v) (f : u≤2*x+1) (g : v≤2*y+1) :
    gain/2-1 ≤ x+y := by linarith

theorem impossible (x y w gain : ℝ) (h : gain/2-1≤x+y)
    (p : 0≤w) (q : 2<w*(gain/2-1)) (e : w*x≤1) (f : w*y≤1) : False := by
  linarith [mul_le_mul_of_nonneg_left h p]

theorem volume (x y p : ℝ) (a : 0≤x) (b : x≤y) (c : 0≤p) :
    p*x^2≤p*y^2 := mul_le_mul_of_nonneg_left (by nlinarith) c

theorem energy (x y z α q : ℝ) (u : x= -3*α-q) (v : y= -4*z+q) :
    x+y= -3*α-4*z := by linarith
theorem width (x y : ℝ) : x*(y^2)=(x*y)*y := by ring
theorem thermal (h u : ℝ) (a : 0≤u) (b : u≤1) :
    0≤(1-(1-h^2)*u)-(1-(1-h)*u)^2 := by
  have he : (1-(1-h^2)*u)-(1-(1-h)*u)^2 = (1-h)^2*u*(1-u) := by ring
  rw [he]; exact mul_nonneg (mul_nonneg (sq_nonneg _) a) (by linarith)

theorem clock (f t s : ℝ) (h : s≠0) : f/s*(s*t)=f*t := by field_simp; ring
theorem ruler (k r s : ℝ) (h : s≠0) : k/s*(s*r)=k*r := by field_simp; ring
theorem link (m t k x : ℝ) : (m*t)*(k*x)=m*k*(t*x) := by ring
end Release
#print axioms Release.staticPair
#print axioms Release.measure
#print axioms Release.riccati2
#print axioms Release.riccati4
#print axioms Release.tangent
#print axioms Release.schwarz
#print axioms Release.cutoff
#print axioms Release.momentLo
#print axioms Release.momentHi
#print axioms Release.mirror
#print axioms Release.jump
#print axioms Release.cone
#print axioms Release.train
#print axioms Release.normGain
#print axioms Release.uncertain
#print axioms Release.endpoints
#print axioms Release.impossible
#print axioms Release.volume
#print axioms Release.energy
#print axioms Release.width
#print axioms Release.thermal
#print axioms Release.clock
#print axioms Release.ruler
#print axioms Release.link

namespace Matching
-- c is d*m^4/(16*pi^2), l is log(m^2/mu^2) - 3/2.
structure Species where
  c : ℝ
  l : ℝ
def cost (xs : List Species) : ℝ := (xs.map (fun a => a.c)).sum
def cold (xs : List Species) : ℝ := (xs.map (fun a => -a.c*a.l)).sum
def slope (xs : List Species) : ℝ := (xs.map (fun a => -a.c*(2*a.l+1))).sum

theorem finiteLog (xs : List Species) :
    -2*cold xs+slope xs = -cost xs := by
  induction xs with
  | nil => simp [slope,cold,cost]
  | cons x xs ih =>
    simp only [cold,slope,cost,List.map_cons,List.sum_cons] at *
    linarith

theorem invariant (xs : List Species) (a b c : ℝ) :
    2*(a-(cold xs+a+b+c))+b+(slope xs+b+2*c) = -cost xs := by
  linarith [finiteLog xs]

theorem nonneg (xs : List Species) (h : ∀ i ∈ xs,0<i.c) : 0≤cost xs := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    have a := h x (by simp)
    have b := ih (by intro i hi; exact h i (by simp [hi]))
    simp only [cost,List.map_cons,List.sum_cons] at *
    linarith

theorem strict (x : Species) (xs : List Species) (h : ∀ i ∈ x::xs,0<i.c)
    (a b c : ℝ) :
    2*(a-(cold (x::xs)+a+b+c))+b+(slope (x::xs)+b+2*c) < 0 := by
  rw [invariant]
  have hx := h x (by simp)
  have hs := nonneg xs (by intro i hi; exact h i (by simp [hi]))
  simp only [cost,List.map_cons,List.sum_cons] at *
  linarith

theorem mirror (v p : ℝ) : 2*(v-v)+(-p)+p=0 := by ring
theorem matched (v p : ℝ) : (v-v=0) ∧ (-p+p=0) ∧ (p-p=0) := by
  constructor
  · ring
  constructor <;> ring

theorem nonlinear (c : ℝ) : 2*(0-1.5*c)+0+1.5*2*c=0 := by ring
theorem profile (z : ℝ) : 1-z/2-z^2/2=(1-z)*(1+z/2) := by ring

theorem pressure (p m : ℝ) (hm : 0<m) :
    p^2 < p^2+m^2 := by nlinarith
end Matching
#print axioms Matching.finiteLog
#print axioms Matching.invariant
#print axioms Matching.nonneg
#print axioms Matching.strict
#print axioms Matching.mirror
#print axioms Matching.matched
#print axioms Matching.nonlinear
#print axioms Matching.profile
#print axioms Matching.pressure
