import Mathlib
namespace L516
open Finset

theorem kernel (q x : ℝ) (hq : 1 < q) (hx : 0 ≤ x) :
    (1-x)/(1+(q-1)*x)-1 = q/(q-1)*(1/(1+(q-1)*x)-1) := by
  have h : 0 < q-1 := by linarith
  have k : 0 < 1+(q-1)*x := by positivity
  field_simp
  <;> ring

theorem classical (q x m : ℝ) (hq : 1 < q) (hx : 0 ≤ x) :
    Real.exp (m*((1-x)/(1+(q-1)*x)-1)) =
    Real.exp (m*q/(q-1)*(1/(1+(q-1)*x)-1)) := by
  rw [kernel q x hq hx]
  congr 1
  ring

theorem flicker (q x m : ℝ) (hq : 1 < q) (hx : 0 ≤ x) (hm : 0 ≤ m) :
    (1+(q-1)*x)/(1+(q-1+q*m)*x) =
    (q-1)/(q-1+q*m)+(q*m)/(q-1+q*m)/(1+(q-1+q*m)*x) := by
  have h : 0 < q-1 := by linarith
  have hq' : 0 < q := by linarith
  have k : 0 < q-1+q*m := by positivity
  have l : 0 < 1+(q-1+q*m)*x := by positivity
  field_simp
  <;> ring

theorem factorial (n : ℕ) : 2*((n:ℝ)-1) ≤ (n:ℝ)*(n-1) := by
  rcases le_or_gt n 1 with h|h
  · have u : (n:ℝ) ≤ 1 := by exact_mod_cast h
    nlinarith
  · have hh : 2 ≤ n := by omega
    have u : (2:ℝ) ≤ n := by exact_mod_cast hh
    nlinarith

theorem collected (s : Finset ℕ) (p : ℕ → ℝ) (hp : ∀ i ∈ s, 0 ≤ p i)
    (h : ∑ i ∈ s, p i = 1) :
    2*((∑ i ∈ s, p i * i)-1) ≤ ∑ i ∈ s, p i * ((i:ℝ)*(i-1)) := by
  calc
    _ = ∑ i ∈ s, (2*(p i*i)-2*p i) := by
      rw [sum_sub_distrib, ← mul_sum, ← mul_sum, h]
      ring
    _ ≤ _ := by
      apply sum_le_sum
      intro i hi
      nlinarith [mul_le_mul_of_nonneg_left (factorial i) (hp i hi)]

theorem split (p η : ℝ) :
    2*p*(η/2)*(η/2) = p*η^2/2 := by ring

theorem rate (q m p : ℝ) :
    p^2*(m*q*(q-1)+q^2*m)+p*(1-p)*q*m = p*q*m*(1+2*p*(q-1)) := by ring

theorem invert (r s : ℝ) : 1-s*(2*r-s*r^2)=(1-s*r)^2 := by ring

theorem dark (n e g : ℝ) (h : e+g=1) :
    (n+1)*e+n*g=n+e := by linear_combination n*h

theorem balance (r p d n : ℝ) : p*(r*d*n)=(p*r)*(d*n) := by ring

theorem thermal (r up down : ℝ) (h : up=r*down) (hd : down=0) : up=0 := by
  rw [h,hd,mul_zero]

theorem steady (r m : ℝ) (h : r<1) (zero : r*m-(m-1)=0) :
    m=1/(1-r) := by
  rw [eq_div_iff (by linarith : 1-r ≠ 0)]
  linarith

theorem trap (x : ℝ) : 4*x*(1-x) ≤ 4*x := by nlinarith [sq_nonneg x]

theorem onepulse (x : ℝ) : 1-(1-2*x)^2=4*x*(1-x) := by ring

theorem charge (p a b : ℝ) : p*(a+b)+(1-p)*(a+b)=a+b := by ring

theorem power (q a b : ℝ) (h : a=b) : q*a=q*b := by rw [h]

theorem urn (d n : ℝ) (h : 0 < d+n) : (n+d)*(n/(n+d))=n := by
  have k : n+d ≠ 0 := by linarith
  field_simp

theorem dilution (q v : ℝ) (hq : q>1) (hv : v>0) : 0 < 2*(q-1)*v := by
  have : 0 < q-1 := by linarith
  positivity
#print axioms kernel
#print axioms classical
#print axioms flicker
#print axioms factorial
#print axioms collected
#print axioms split
#print axioms rate
#print axioms invert
#print axioms dark
#print axioms balance
#print axioms thermal
#print axioms steady
#print axioms trap
#print axioms onepulse
#print axioms charge
#print axioms power
#print axioms urn
#print axioms dilution
end L516
