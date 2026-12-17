import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
namespace Winding
-- X is comoving winding density. Each piece has a monotone X.
theorem budget (S W X : ℝ) (hs : 40*W ≤ S)
    (hx : |X| ≤ (4/79)*(1/10)*W) : |X| ≤ S/7900 := by linarith
theorem excursion (S x y d : ℝ) (hx : |x| ≤ S/7900) (hy : |y| ≤ S/7900)
    (h : d ≤ |y-x|/5) : d ≤ S/19750 := by
  have he := abs_sub y x
  linarith
theorem chain (S : ℕ → ℝ) (B : ℝ) (n : ℕ)
    (h : ∀ i, i<n → S (i+1) - S i ≤ B/19750) :
    S n - S 0 ≤ n * (B/19750) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have b := h n (Nat.lt_succ_self n)
    rw [Nat.cast_succ,add_mul,one_mul]
    linarith
theorem reversal_floor (S S₀ n : ℝ) (hp : 0<S) (ha : S-S₀ ≥ 13*S/100)
    (h : S-S₀ ≤ n*(S/19750)) : 2567 < n := by
  by_contra! h'
  nlinarith
-- Signed entropy balance and Onsager work.
theorem first_law (d w X : ℝ) : d*X = w*X + (d-w)*X := by ring
theorem passive (d w J L : ℝ) (hL : 0 ≤ L) (hJ : J=L*(d-w)) :
    0 ≤ (d-w)*J := by
  rw [hJ,show (d-w)*(L*(d-w))=L*(d-w)^2 by ring]
  exact mul_nonneg hL (sq_nonneg _)
theorem split (d w e : ℝ) :
    (1+e)/2*(d-w)^2+(1-e)/2*(-d-w)^2 =
      (1-e^2)*d^2+(w-e*d)^2 := by ring
theorem flows (d w e : ℝ) :
    (1+e)/2*(d-w)+(1-e)/2*(-d-w)=e*d-w ∧
    (1+e)/2*(d-w)-(1-e)/2*(-d-w)=d-e*w := by constructor <;> ring
theorem invisible (d : ℝ) : (d:ℝ)/2 + (-d)/2=0 ∧
    d*(d/2) + (-d)*((-d)/2) = d^2 := by constructor <;> ring
-- Radiation density c T^4. In the pure thermal effective law the positive T
-- derivative can be changed at zero without changing the energy identity there.
theorem warm (T H c k v : ℝ) :
    T^3*(k*v^2-4*c*H*T)+4*H*(c*T^4) = k*T^3*v^2 := by ring
theorem cold (dT H c k v : ℝ) :
    4*c*(0:ℝ)^3*dT+4*H*(c*0^4) = k*0^3*v^2 := by ring
theorem cool_barrier (T H c J : ℝ) (ht : 0<T) (hc : 0<c) (hh : 0<H)
    (h : J ≤ 2*c*H*T^4) : J-4*c*H*T^4 < 0 := by
  linarith [show 0 < c*H*T^4 by positivity]
-- Drag may be arbitrarily state dependent.
theorem stress (l Q g h a F b : ℝ) :
    -4*a*Q*(1-Q^2)*l + 4*l*(3*a*Q*(1-Q^2)-(3*h+g)*l)/3
     + (4*g*l^2/3-h*(4*b-F)) = -h*(4*l^2 + 4*b-F) := by ring
-- Opposite thermal kick into bath and field, to first order.
theorem noise_exchange (l dl : ℝ) : 4*l*dl/3 + (-4*l*dl/3)=0 := by ring
-- Narrow-band complex response. Different sources add at fixed expansion history.
theorem coherent (a b c d : ℝ) :
    (a+c)^2+(b+d)^2=a^2+b^2+(c^2+d^2)+2*(a*c+b*d) := by ring
#print axioms budget
#print axioms excursion
#print axioms chain
#print axioms reversal_floor
#print axioms first_law
#print axioms passive
#print axioms split
#print axioms flows
#print axioms invisible
#print axioms warm
#print axioms cold
#print axioms cool_barrier
#print axioms stress
#print axioms noise_exchange
#print axioms coherent
end Winding

namespace Gauge
-- d = signed velocity/(8π² f), a,b weak and hypercharge couplings.
theorem neutral (p d a b z : ℝ) :
    p^2*(p^2+z^2+d*p*(a^2-b^2))-(d*p*a*b)^2 =
    p^2*((p+d*(a^2-b^2)/2)^2+z^2-d^2*(a^2+b^2)^2/4) := by ring
theorem charged (p d a w : ℝ) :
    p^2+w^2+d*p*a^2=(p+d*a^2/2)^2+w^2-d^2*a^4/4 := by ring
theorem det_sign (p u z v : ℝ) (hp : p≠0) (h : v^2 < z^2) :
    0 < p^2*(u^2+z^2-v^2) := by
  have ha : 0 < u^2+z^2-v^2 := by nlinarith [sq_nonneg u]
  exact mul_pos (sq_pos_of_ne_zero hp) ha
theorem mode (p v : ℝ) : 4*(p*v-p^2) ≤ v^2 := by
  nlinarith [sq_nonneg (2*p-v)]
-- Matter budget in H0 units. r=sqrt(rho/A); h=H/H0 ≥ r/2.
theorem integrated (r dr h K D : ℝ) (hr : 0 < r)
    (hh : r ≤ 2*h) (hk : 0 ≤ K) (hd : K ≤ D)
    (he : 2*r*dr = -3*h*D) : 3*K ≤ -4*dr := by
  apply le_of_mul_le_mul_left _ hr
  nlinarith [mul_nonneg (show 0 ≤ 2*h-r by linarith) hk,
    mul_nonneg (show 0 ≤ h by linarith) (sub_nonneg.mpr hd)]
#print axioms neutral
#print axioms charged
#print axioms det_sign
#print axioms mode
#print axioms integrated
end Gauge
