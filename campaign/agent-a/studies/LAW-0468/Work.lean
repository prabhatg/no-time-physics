import Mathlib
namespace L468

theorem projection (a b c d w : ℝ) :
    a*(d-w*a)-b*(c+w*b)=a*d-b*c-w*(a^2+b^2) := by ring

theorem radial (a b c d w : ℝ) :
    a*(c+w*b)+b*(d-w*a)=a*c+b*d := by ring

theorem dissipation (v j I w : ℝ) (h : w*I=j) :
    v-w*j=v-2*w*j+w^2*I := by rw [← h]; ring

theorem heat (e A B h k : ℝ) (ha : e=A+h) (hb : e=B+k) :
    k-h=A-B := by linarith

theorem barriers (a b c : ℝ) : (c-b)-(c-a)=a-b := by ring

theorem ordering (a b c : ℝ) (h : a>b) : c-b>c-a := by linarith

theorem mixed (a x y k j t : ℝ) (h : k*x=j) :
    k*y^2/2-j*a^2*y+t*a^4=k*(y-x*a^2)^2/2+(t-k*x^2/2)*a^4 := by
  rw [← h]; ring

theorem soft (a l b : ℝ) (h : 4*b*a^2=l) :
    16*b*(l*a^2/2-b*a^4)=l^2 := by rw [← h]; ring

theorem curvature (a l b : ℝ) (h : 4*b*a^2=l) :
    l-12*b*a^2= -2*l := by linarith

theorem action (w b D S : ℝ) (h : 16*b*D=w^4) (g : 3*b*S=w^3) :
    b*(3*w*S-16*D)=0 := by linear_combination w*g-h

theorem relaxation (t c : ℝ) (h : 2*t<c) : t-c/2<0 := by linarith

theorem life (r B x k : ℝ) (h : r^2*B>x+k) : x+k-r^2*B<0 := by linarith

theorem parity (s : ℝ) : (-s)^2/2=s^2/2 := by ring

theorem variation (s d : ℝ) : (s+d)^2/2-s^2/2=s*d+d^2/2 := by ring

theorem beat (A B r : ℝ) : (A-r)-(B-r)=A-B := by ring

theorem crossing (a b t : ℝ) (h : a=b) :
    ((a-b)/2)^2+t^2=t^2 := by rw [h]; ring

theorem slope (a b x y t : ℝ) (h : a=b) (k : t ≠ 0)
    (g : 2*t*x=(a-b)*y) : x=0 := by
  have p : (2*t)*x=0 := by rw [g,h]; ring
  exact (mul_eq_zero.mp p).resolve_left (by exact mul_ne_zero (by norm_num) k)

theorem angular (p q c : ℝ) (h : 0 ≤ c) : 0 ≤ c*(p-q)^2 :=
  mul_nonneg h (sq_nonneg _)

theorem flux (a b c d : ℝ) (h : a-b=c-d) (g : c=d) : a=b := by linarith

theorem sign (a b : ℝ) (h : b>0) (k : a>b) : a^2>b^2 := by nlinarith

end L468
#print axioms L468.projection
#print axioms L468.radial
#print axioms L468.dissipation
#print axioms L468.heat
#print axioms L468.barriers
#print axioms L468.ordering
#print axioms L468.mixed
#print axioms L468.soft
#print axioms L468.curvature
#print axioms L468.action
#print axioms L468.relaxation
#print axioms L468.life
#print axioms L468.parity
#print axioms L468.variation
#print axioms L468.beat
#print axioms L468.crossing
#print axioms L468.slope
#print axioms L468.angular
#print axioms L468.flux
#print axioms L468.sign
