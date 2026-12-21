import Mathlib

noncomputable section
namespace L391

theorem vectorIso (x y z : ℝ)
    (h : ∀ a b c : ℝ, x*a+y*b+z*c = x*a+y*(-b)+z*(-c))
    (j : ∀ a b c : ℝ, x*a+y*b+z*c = x*(-a)+y*b+z*(-c)) :
    x=0 ∧ y=0 ∧ z=0 := by
  have hx := j 1 0 0
  have hy := h 0 1 0
  have hz := h 0 0 1
  constructor
  · linarith
  constructor <;> linarith

def form (a b c d e f x y z : ℝ) :=
  a*x^2+b*y^2+c*z^2+2*d*x*y+2*e*y*z+2*f*z*x

theorem tensorIso (a b c d e f : ℝ)
    (hx : ∀ x y z, form a b c d e f x y z = form a b c d e f x (-y) (-z))
    (hy : ∀ x y z, form a b c d e f x y z = form a b c d e f (-x) y (-z))
    (hc : ∀ x y z, form a b c d e f x y z = form a b c d e f y z x)
    (pos : ∀ x y z, 0 ≤ form a b c d e f x y z) :
    0 ≤ a ∧ b=a ∧ c=a ∧ d=0 ∧ e=0 ∧ f=0 := by
  have hab := hc 0 1 0
  have hac := hc 1 0 0
  have hd := hx 1 1 0
  have he := hy 0 1 1
  have hf := hx 1 0 1
  have ha := pos 1 0 0
  unfold form at hab hac hd he hf ha
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem heat (m E k : ℝ) (hm : 0 < m) (hE : 0 < E) (hk : 0 ≤ k) :
    (m/E)*(k*(3*E/m^2)) = 3*k/m ∧ 0 ≤ 3*k/m := by
  constructor
  · field_simp <;> ring
  · positivity

theorem exchange (M V R q t : ℝ) :
    (M+q-t)+(V-q)+(R+t) = M+V+R := by ring

theorem ledger (M V R q t : ℕ → ℝ)
    (m : ∀ i, M (i+1)=M i+q i-t i)
    (v : ∀ i, V (i+1)=V i-q i)
    (r : ∀ i, R (i+1)=R i+t i) (n : ℕ) :
    M n+V n+R n=M 0+V 0+R 0 := by
  induction n with
  | zero => rfl
  | succ i ih => rw [m i,v i,r i,exchange,ih]

theorem closure (a b c d : ℝ) (q : ℝ) (ab : b-a=q) (bc : c-b=0)
    (cd : d-c=0) (da : a-d=0) : q=0 := by linarith

theorem curvature (a b c x y z : ℝ) (h : a-2*b+c=0)
    (m : ℝ) (h1 : |x-a| ≤ m) (h2 : |y-b| ≤ m) (h3 : |z-c| ≤ m) :
    x-2*y+z ≤ 4*m := by
  rw [abs_le] at h1 h2 h3
  linarith

#print axioms vectorIso
#print axioms tensorIso
#print axioms heat
#print axioms exchange
#print axioms ledger
#print axioms closure
#print axioms curvature

theorem lag {ι : Type} [Fintype ι] (p x noise : ι → ℝ)
    (orth : ∑ i, p i*x i*noise i=0) :
    (∑ i, p i*x i*(-(x i+noise i))) = -(∑ i, p i*x i^2) := by
  calc
    _ = ∑ i, (-(p i*x i^2) - p i*x i*noise i) :=
      Finset.sum_congr rfl fun i _ => by ring
    _ = _ := by rw [Finset.sum_sub_distrib, Finset.sum_neg_distrib, orth, sub_zero]

theorem noCooling (m E k : ℝ) (hm : 0 < m) (hE : 0 < E) (hk : 0 < k) :
    0 < m/E*(k*(3*E/m^2)) := by positivity

#print axioms lag
#print axioms noCooling
end L391
