import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Mixed
theorem rotate (a b c d : ℝ) :
  (a+b)*(c-d)+(a-b)*(c+d)=2*(a*c-b*d) := by ring

theorem energy (z p j k v o n : ℝ) :
  z*(k*p)+p*((v-k)*z-o*j)+j*(o*p-n*j)+n*j^2=v*p*z := by ring

theorem reaction (l a w : ℝ) :
  4*l/3*(-3*a*w/2)+2*a*l*w=0 := by ring

theorem exchange (e b j h mu o n dmu curlE : ℝ) :
  o*mu*e*b = (3*h*mu*j*b + mu*(o*e-(2*h+n)*j)*b +
  mu*j*(-2*h*b-curlE)+dmu*j*b) +
  ((h+n)*mu-dmu)*j*b+mu*j*curlE := by ring

theorem frozen (lam k v n o p j : ℝ)
    (h : lam*p=(v-k)-o*j) (g : (lam+n)*j=o*p)
    (a : lam=k*p) :
    (lam+n)*(lam^2-k*(v-k))+o^2*lam=0 := by
  linear_combination k*(lam+n)*h - k*o*g + ((lam+n)*lam+o^2)*a

theorem lossless (k v o lam : ℝ) (a : v^2 ≤ 4*o^2) (b : 0 < lam) :
    0 < lam^2-k*(v-k)+o^2 := by
  nlinarith [sq_nonneg (2*k-v)]

theorem relax (lam k v n o : ℝ) (a : 0 < lam) (b : 0 ≤ n)
    (c : (lam+n)*(lam^2-k*(v-k))+o^2*lam=0) :
    4*o^2*lam ≤ (lam+n)*v^2 := by
  nlinarith only [c, mul_nonneg (show 0 ≤ lam+n by linarith)
    (show 0 ≤ 4*lam^2+(2*k-v)^2 by positivity)]

theorem self (E B W r : ℝ) (a : W^2 ≤ 4*E*B) (b : 3*r=E*B) :
    W^2 ≤ 12*r := by linarith

theorem wick (e b : ℝ) :
    3*(3*e^2)*(3*b^2)+18*e^2*b^2=5/9*((3*e)*(3*b))^2 := by ring

theorem localBalance (s n h k div ds loss : ℝ) :
    k*s^2 = (3*h*s*n+ds*n+s*(k*s-3*h*n-div-loss))-ds*n+s*div+s*loss := by ring

theorem necessary (k D delta C I R J : ℝ) (a : 0 ≤ k) (b : 0 ≤ I)
    (hyp : (D*(1-delta))^2 ≤ 12*I*J)
    (cap : 2*k*J ≤ C*D*R) :
    k*(D*(1-delta))^2 ≤ 6*I*(C*D*R) := by
  linarith only [mul_le_mul_of_nonneg_left hyp a,mul_le_mul_of_nonneg_left cap b]

theorem firstHit (W h F V e Y : ℝ)
    (a : F*h^2+h*V=e+Y^2/4) (b : W=2*F*h+V) :
    W^2=4*F*e+F*Y^2+V^2 := by
  rw [b]
  linear_combination 4*F*a

theorem standing (a b : ℝ) :
   a*0+0*b=0 ∧ 0*a+b*0=0 ∧ a*a+b*b=a^2+b^2 := by
  constructor
  · ring
  constructor <;> ring

theorem phase (x y a b h : ℝ) :
    (x+a)^2+(y+b)^2+3*h*(x+a)*(y+b)=
    (x^2+y^2+3*h*x*y)+(a^2+b^2+3*h*a*b)+2*(x*a+y*b)+3*h*(x*b+y*a) := by ring

theorem phasor (y v h s : ℝ) (a : s^2 = 1-9*h^2/4) :
    (s*y)^2+(v+3*h*y/2)^2=y^2+v^2+3*h*y*v := by
  linear_combination y^2*a

theorem shifted (j n phase0 phase1 : ℝ)
    (h : phase1-phase0=2*j) :
    (phase1+n)-(phase0+n)=2*j := by linarith

theorem ohmic (e b mu s : ℝ) :
    4*s*(mu*e*b-s*e^2)=mu^2*b^2-(2*s*e-mu*b)^2 := by ring
#print axioms rotate
#print axioms energy
#print axioms reaction
#print axioms exchange
#print axioms frozen
#print axioms lossless
#print axioms relax
#print axioms self
#print axioms wick
#print axioms localBalance
#print axioms necessary
#print axioms firstHit
#print axioms standing
#print axioms phase
#print axioms phasor
#print axioms shifted
#print axioms ohmic
end Mixed
