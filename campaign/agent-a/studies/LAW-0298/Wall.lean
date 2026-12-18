import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
namespace Wall

def ok (m n : ℤ) : Prop :=
  ((2*m*m-2)*n)%(48*m) = 0 ∧ ((m+1)*n)%(2*m) = 0

theorem z4 (n : ℤ) : ok 2 n ↔ n % 16 = 0 := by unfold ok; omega
theorem z8 (n : ℤ) : ok 4 n ↔ n % 32 = 0 := by unfold ok; omega
theorem z16 (n : ℤ) : ok 8 n ↔ n % 64 = 0 := by unfold ok; omega
theorem z32 (n : ℤ) : ok 16 n ↔ n % 128 = 0 := by unfold ok; omega
theorem accidental : ¬ok 16 16 ∧ ¬ok 16 48 := by rw [z32,z32]; decide
theorem repaired : ok 2 16 ∧ ok 2 48 := by rw [z4,z4]; decide
theorem lift : ((32^2+3*32+2:ℤ)*16)%192=96 := by decide
theorem weak : (4:ℤ)%32 ≠ 0 ∧ (4:ℤ)%4=0 := by decide
theorem stabilizer (j : ℤ) : (4*j)%32=0 ↔ j%8=0 := by omega
theorem balanced : (1:ℤ)-3+3-1=0 := by decide
theorem recursion (t : ℝ) (n : ℕ) : t*t^n-t^(n+1)=0 := by ring
theorem null4 (t a b c : ℝ) :
  t*a+t*(t*b-a)+t^2*(t*c-b)+t^3*(-c)=0 := by ring
theorem end4 (t a b c d : ℝ) :
  t*a+t*(t*b-a)+t^2*(t*c-b)+t^3*(t*d-c)=t^4*d := by ring
theorem geo (t : ℝ) : (1-t^2)*(1+t^2+t^4+t^6)=1-t^8 := by ring
theorem leakage (s u t : ℝ) (h : u^2 ≤ s) :
    (t*u)^2 ≤ t^2*s := by rw [mul_pow]; exact mul_le_mul_of_nonneg_left h (sq_nonneg t)
theorem weight : (1:ℕ)+2^2+2^4+2^6=85 ∧ (1:ℕ)+6^2+6^4+6^6=47989 := by decide
theorem gap (t c : ℝ) (ht : 0 ≤ t) (hc : c ≤ 1) :
    (t-1)^2 ≤ 1+t^2-2*t*c := by nlinarith
theorem inversion (n p : ℤ) : 2*(n-(n-1))*p=2*p := by ring
theorem surplus (a b : ℤ) (h : a+b=0) (k : a-b=4) :
    a=2 ∧ b= -2 := by omega
theorem fluxrank (r : ℤ) (l : 250 ≤ r) (u : r ≤ 250) : 2*(252-r)=4 := by omega
theorem twisted (x y : ℝ) (h : x^2+y^2=0) : y=0 := by nlinarith [sq_nonneg x]
theorem reset (s g m c : ℝ) (hs : 0 ≤ s)
    (h : (g-m)*s^2 ≤ 2*c*s) (hc : 0 ≤ c) :
    (g-m)*s ≤ 2*c := by
  rcases hs.eq_or_lt with hz|hp
  · subst s; simp; linarith
  · apply le_of_mul_le_mul_right _ hp
    nlinarith
theorem star : (32:ℕ)^2*12<111^2 ∧ (4:ℕ)^2*12<14^2 ∧ (50:ℕ)*4*492<314^2 := by decide
theorem residual (s g b x c : ℝ) (hc : 0≤c) (h : b≤s) (j : x≤314*g) :
    c*(b+x) ≤ c*(s+314*g) := mul_le_mul_of_nonneg_left (by linarith) hc
theorem tail (t e v : ℝ) (b : e^2*t^2 ≤ v^2)
    (c : 0≤v) : e*t ≤ v := by nlinarith [show (e*t)^2 ≤ v^2 by rwa [mul_pow]]
theorem benchmark (s d y : ℝ)
    (h : (1000000-111)*s ≤ 28)
    (b : d ≤ 6*(s+314/1000000))
    (a : y ≤ 100*d+6/1000000) (p : 0≤y) :
    95/100 < 1-y^2 := by
  have hy : y ≤ 21/100 := by linarith
  nlinarith
theorem readout (s : ℝ) (p : 0 ≤ s) (h : (1000000-111)*s ≤ 28) :
    249/1000 < 1/4-s ∧ s^2 < 1/1000000000 := by
  have hx : s ≤ 3/100000 := by linarith
  constructor
  · linarith
  · nlinarith
theorem pole (a x y : ℝ) (h : a*x=y) : a^2*x^2=y^2 := by rw [← h,mul_pow]
theorem moments (m r : ℝ) :
    (3*r^2-2*r)+(3*(m-r)^2-2*(m-r))+r*(m-r)=3*m^2-2*m-5*r*(m-r) := by ring
theorem first (m r : ℤ) (h : 1≤r) (a : r≤m-1) : m-1≤r*(m-r) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr a)]
theorem sector32 : (5:ℚ)*(32-1)/2=155/2 := by norm_num
theorem delay (s : ℝ) : (1+1/2:ℝ)*(2/3*s)=s := by ring
theorem clock (r t : ℝ) : (2*r)*(t/2)=r*t := by ring
theorem ruler (n a : ℝ) : n*(2*a)=2*(n*a) := by ring
theorem prob (x : ℝ) : x^2+(1-x)*(1+x)=1 := by ring
end Wall
#print axioms Wall.z4
#print axioms Wall.z8
#print axioms Wall.z16
#print axioms Wall.z32
#print axioms Wall.accidental
#print axioms Wall.repaired
#print axioms Wall.lift
#print axioms Wall.weak
#print axioms Wall.stabilizer
#print axioms Wall.balanced
#print axioms Wall.recursion
#print axioms Wall.null4
#print axioms Wall.end4
#print axioms Wall.geo
#print axioms Wall.leakage
#print axioms Wall.weight
#print axioms Wall.gap
#print axioms Wall.inversion
#print axioms Wall.surplus
#print axioms Wall.fluxrank
#print axioms Wall.twisted
#print axioms Wall.reset
#print axioms Wall.star
#print axioms Wall.residual
#print axioms Wall.tail
#print axioms Wall.benchmark
#print axioms Wall.readout
#print axioms Wall.pole
#print axioms Wall.moments
#print axioms Wall.first
#print axioms Wall.sector32
#print axioms Wall.delay
#print axioms Wall.clock
#print axioms Wall.ruler
#print axioms Wall.prob

namespace Wall
theorem charges : (5*1-2*1:ℤ)=3 ∧ (5*(-1)-2*(-4):ℤ)=3 ∧ (5*(-1)-2*2:ℤ)= -9 ∧
    (5*(-3)-2*(-3):ℤ)= -9 ∧ (5*3-2*6:ℤ)=3 ∧ (5*3-0:ℤ)=15 := by decide
theorem majorana (x : ℤ) (h : x%2=1) : 2*x%4=2 := by omega
theorem broken : (2*((-3:ℤ)-2))%4=2 ∧ (2*((-3:ℤ)-2)+2)%4=0 := by decide
theorem mixing : ((-3:ℤ)-2+5)%4=0 := by decide
theorem rescale (f m : ℝ) : (4*f)*m^2=f*(2*m)^2 := by ring
theorem identical (P Q : ℕ → ℝ) (h : ∀ i, P i = Q i) (f : ℕ → ℝ) (n : ℕ) :
    (∑ i ∈ Finset.range n, f i * P i) = ∑ i ∈ Finset.range n, f i * Q i := by
  rw [funext h]
end Wall
#print axioms Wall.charges
#print axioms Wall.majorana
#print axioms Wall.broken
#print axioms Wall.mixing
#print axioms Wall.rescale
#print axioms Wall.identical
