import Mathlib

namespace L450

theorem port (x y c s : ℝ) (trig : c^2+s^2=1) :
    (x-c*y)^2+(s*y)^2 = x^2+y^2-2*c*x*y := by
  linear_combination y^2*trig

theorem bands (a g j d : ℝ) :
    (j*d+2*g+a)-(j*d+a)=2*g := by ring

theorem lock (j g : ℝ) (eq : j=g) (pos : 0<g) (h : 4*j*g=1) :
    g=1/2 := by rw [eq] at h; nlinarith

theorem recoil (u : ℝ) (h : u+u^2/2=1) :
    (u+1)^2=3 := by linarith

theorem uniqueRoot (u v : ℝ) (hu : 0≤u) (hv : 0≤v)
    (p : u+u^2/2=1) (q : v+v^2/2=1) : u=v := by
  have h : (u-v)*(2+u+v)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by linarith))

theorem threshold (w m : ℝ) (a : w≥m) (b : m≥0) (h : w+(w^2-m^2)/2=1) :
    m ≤ 1 := by nlinarith [mul_nonneg (sub_nonneg.mpr a) (show 0 ≤ w+m by linarith)]

theorem work (g a b i j : ℝ) (h : g*(1-a)+i=g*(1-b)+j) :
    j-i=g*(b-a) := by linarith

theorem waveOnly (j d w : ℝ) (hj : j=1/2) (hd : d=4) (hw : w=2) :
    j*d=w := by rw [hj,hd,hw]; norm_num

theorem finiteBudget (p q b r t : ℝ) (hp : p ≤ b) (hq : -b ≤ q)
    (h : p-q=r*t) : r*t ≤ 2*b := by linarith

theorem echo (x : ℝ) : 4*(1-x)-(1-(2*x^2-1))=2*(1-x)^2 := by ring

theorem inertia (f r m : ℝ) (pos : 0<m) (h : r*m=1)
    : r*(m-m*f)=1-f := by linear_combination (1-f)*h

theorem cancellation (r m b : ℝ) (h : r*m=1) :
    (r*m)*b=b := by rw [h]; ring

theorem contrast (a b k : ℝ) : (1+k*a)-(1+k*b)=k*(a-b) := by ring

theorem universal (a b k : ℝ) (diff : a≠b) (equal : 1+k*a=1+k*b) :
    k=0 := by
  have h : k*(a-b)=0 := by linarith
  exact (mul_eq_zero.mp h).resolve_right (sub_ne_zero.mpr diff)

theorem filtered (u : ℝ) (lo : 73/100 ≤ u) (hi : u ≤ 74/100) :
    (1-u^2/12)^2 < 915/1000 := by
  have a : 0 ≤ 1-u^2/12 := by nlinarith
  have b : 1-u^2/12 < 956/1000 := by nlinarith
  nlinarith [mul_pos (sub_pos.mpr b) (show 0 < 956/1000+(1-u^2/12) by linarith)]

theorem margin (bias : ℝ) (b : |bias| ≤ 1/100) :
    (1-915/1000)/2-bias > 3/100 := by
  have h := (abs_le.mp b).2
  linarith

end L450

#print axioms L450.port
#print axioms L450.bands
#print axioms L450.lock
#print axioms L450.recoil
#print axioms L450.uniqueRoot
#print axioms L450.threshold
#print axioms L450.work
#print axioms L450.waveOnly
#print axioms L450.finiteBudget
#print axioms L450.echo
#print axioms L450.inertia
#print axioms L450.cancellation
#print axioms L450.contrast
#print axioms L450.universal
#print axioms L450.filtered
#print axioms L450.margin
