import Mathlib
noncomputable section
namespace L380
open Finset

def test (x y z : ℝ) := 8*x-9*y+z
def obs (a b t : ℝ) := a+b*t^3
def newton (k g t r : ℝ) := k*g*t^2/r^2
theorem scale (k g t r s : ℝ) (hs : s≠0) :
    newton k g (s*t) (s*r)=newton k g t r := by
  unfold newton
  rw [mul_pow, mul_pow, ← mul_div_mul_left (k*g*t^2) (r^2) (pow_ne_zero 2 hs)]
  ring
theorem action (T a b s : ℝ) (hs : s ≠ 0) :
    (s*T)*(1/(s*a)-1/(s*b))=T*(1/a-1/b) := by
  simp only [one_div,mul_inv]
  rw [← mul_sub]
  calc
    _ = (s*s⁻¹)*(T*(a⁻¹-b⁻¹)) := by ring
    _ = _ := by rw [mul_inv_cancel₀ hs,one_mul]
theorem tidal (r t s : ℝ) : s*r*(s*t)^2 = s^3*(r*t^2) := by ring
theorem quadrupole (r t s : ℝ) : (s*r)^2*(s*t)^2 = s^4*(r^2*t^2) := by ring
theorem null (a b : ℝ) : test (obs a b 1) (obs a b 2) (obs a b 4)=0 := by
  unfold test obs
  ring
theorem predict (x y z : ℝ) : test x y z=0 ↔ z=9*y-8*x := by
  unfold test
  constructor <;> intro h <;> linarith
theorem fits (x y : ℝ) : obs ((8*x-y)/7) ((y-x)/7) 1=x ∧
    obs ((8*x-y)/7) ((y-x)/7) 2=y := by
  unfold obs
  constructor <;> ring
theorem unique (a b c : ℝ) (h : a+b+c=0) (j : a+8*b+64*c=0) :
    a=8*c ∧ b= -9*c := by constructor <;> linarith
theorem superpose (a b x y z : ℝ) :
    test (obs a b 1+x) (obs a b 2+y) (obs a b 4+z)=test x y z := by
  unfold test obs
  ring
theorem excess (d : ℝ) : test d (16*d) (256*d)=120*d := by unfold test; ring
theorem alias (d : ℝ) : test d d d=0 := by unfold test; ring
theorem mimic (x y z u v w : ℝ) :
    test (x+(u-x)) (y+(v-y)) (z+(w-z))=test u v w := by simp
theorem pole (x y z : ℝ) (h : 0 < x-y) (k : y-z ≤ 4*(x-y)) :
    4*(x-y) ≤ test x y z ∧ 0 < test x y z := by
  unfold test
  constructor <;> linarith
theorem kernel (t : ℝ) (p : 0<t) (q : t≤1) :
    0 < 8*t-4*t^2 ∧ 4*t ≤ 8*t-4*t^2 := by
  constructor <;> nlinarith
theorem decreasing (a b : ℝ) (ha : 0≤a) (hb : b≤1) (h : a<b) :
    8*a-4*a^2 < 8*b-4*b^2 := by nlinarith
theorem arc (x y a b : ℝ) (hx : 0<x) (hy : y ≤ 4*x)
    (p : 3/4*x ≤ a) (q : b ≤ 4/3*y) : b < 8*a := by linarith
theorem mix {ι : Type} (s : Finset ι) (w x y z : ι → ℝ)
    (p : ∀ i ∈ s, 0 ≤ w i)
    (q : ∀ i ∈ s, 0 ≤ test (x i) (y i) (z i)) :
    0 ≤ test (∑ i ∈ s, w i*x i) (∑ i ∈ s, w i*y i) (∑ i ∈ s, w i*z i) := by
  unfold test
  rw [mul_sum,mul_sum,← sum_sub_distrib,← sum_add_distrib]
  apply sum_nonneg
  intro i hi
  have h := mul_nonneg (p i hi) (q i hi)
  unfold test at h
  linarith
theorem weight {ι : Type} (s : Finset ι) (w f : ι → ℝ) (lo : ℝ)
    (p : ∀ i ∈ s, 0 ≤ w i) (q : ∀ i ∈ s, lo ≤ f i)
    (n : ∑ i ∈ s, w i=1) : lo ≤ ∑ i ∈ s, w i*f i := by
  have h := sum_le_sum (s:=s) (fun i hi => mul_le_mul_of_nonneg_left (q i hi) (p i hi))
  rw [← sum_mul,n,one_mul] at h
  exact h
theorem recoil (m h k : ℝ) (hm : m ≠ 0) (hh : h ≠ 0) :
    m/h*(h*k/m)=k := by field_simp
theorem arm (r d : ℝ) (l : r-d ≠ 0) (u : r+d ≠ 0) :
    1/(r-d)-1/(r+d)=2*d/((r-d)*(r+d)) := by field_simp; ring
theorem even (r v : ℝ) : (r+v)^2+(r-v)^2=2*(r^2+v^2) := by ring
theorem momentum (p q k : ℝ) : (p+k)+(q-k)=p+q := by ring
theorem energy (p q k : ℝ) : (p+k)^2+(q-k)^2-(p^2+q^2)=2*k*(p-q+k) := by ring
theorem packet (x d : ℝ) : x-2*(x+d)+(x+2*d)=0 := by ring
theorem env (p q d : ℝ) : (p+d)+(q-d)=p+q := by ring
theorem fringe (a b : ℝ) : (a+b)^2+(a-b)^2=2*(a^2+b^2) := by ring
theorem quench (a b : ℝ) : a^2+b^2-2*a*b=(a-b)^2 := by ring
theorem four (x y z : ℝ) (h : x + y = z) :
    (x+y)^2-z^2=0 := by rw [h,sub_self]
theorem cutoff (p q d : ℝ) (h : p-q≤d) (j : q-p≤d) : |p-q|≤d := by
  rw [abs_le]
  constructor <;> linarith
theorem bias (p q a b : ℝ) :
    (p*a+(1-p)*b)-(q*a+(1-q)*b)=(p-q)*(a-b) := by ring
theorem visibility (a b p : ℝ) :
    (p*a+(1-p)*b)^2+(p*b-(1-p)*a)^2=(p^2+(1-p)^2)*(a^2+b^2) := by ring
theorem precision (a b c d : ℝ) (h : |a|≤d) (j : |b|≤d) (k : |c|≤d) :
    |test a b c|≤18*d := by
  unfold test
  simp only [abs_le] at *
  constructor <;> linarith
theorem overlap (t r s : ℝ) : (s*t-s*r/2)^2=s^2*(t-r/2)^2 := by ring
theorem clock (t v : ℝ) (ht : 0≤t) (hv : 0≤v) (h : t^2=v^2) : t=v := by nlinarith
theorem gap (t x y : ℝ) (a : x≤2*t) (b : y≤2*t)
    (h : (t-x/2)^2=(t-y/2)^2) : x=y := by nlinarith
theorem ratio (d a b : ℝ) (hd : d≠0) : (d*a)/(d*b)=a/b := by
  simp [mul_div_mul_left _ _ hd]
theorem conformal (r v s : ℝ) (h : s≠0) : r/s^2*(s^2*v)=r*v := by field_simp; ring
theorem separate (x y : ℝ) (h : x+y=0) : x= -y := by linarith
theorem signSym (k x y : ℝ) : (k*x-k*y)^2=k^2*(x-y)^2 := by ring
theorem invisible (x b d : ℝ) : (x+d)+(b-d)=x+b := by ring
theorem support (x y z : ℝ) : test x y z=7*((x-y)+(x-2*y+z)/7) := by
  unfold test
  ring
end L380
#print axioms L380.scale
#print axioms L380.action
#print axioms L380.tidal
#print axioms L380.quadrupole
#print axioms L380.null
#print axioms L380.predict
#print axioms L380.fits
#print axioms L380.unique
#print axioms L380.superpose
#print axioms L380.excess
#print axioms L380.alias
#print axioms L380.mimic
#print axioms L380.pole
#print axioms L380.kernel
#print axioms L380.decreasing
#print axioms L380.arc
#print axioms L380.mix
#print axioms L380.weight
#print axioms L380.recoil
#print axioms L380.arm
#print axioms L380.even
#print axioms L380.momentum
#print axioms L380.energy
#print axioms L380.packet
#print axioms L380.env
#print axioms L380.fringe
#print axioms L380.quench
#print axioms L380.four
#print axioms L380.cutoff
#print axioms L380.bias
#print axioms L380.visibility
#print axioms L380.precision
#print axioms L380.overlap
#print axioms L380.clock
#print axioms L380.gap
#print axioms L380.ratio
#print axioms L380.conformal
#print axioms L380.separate
#print axioms L380.signSym
#print axioms L380.invisible
#print axioms L380.support
