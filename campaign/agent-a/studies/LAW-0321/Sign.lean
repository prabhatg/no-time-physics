import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

open Finset
namespace Height

theorem cross (x y a b : ℝ) (_hx : 0 ≤ x) (_hy : 0 ≤ y) (hb : 0 ≤ b)
    (h : x ≤ a) (k : y ≤ a) (j : x*y ≤ a*b) : x+y ≤ a+b := by
  by_cases p : 0<a
  · apply le_of_mul_le_mul_left _ p
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr k)]
  · linarith

variable {ι : Type} [LinearOrder ι]

theorem pair (a b c d : ι → ℝ) (ha : ∀ i,0 ≤ a i) (hb : ∀ i,0 ≤ b i)
    (hc : ∀ i,0 ≤ c i) (hd : ∀ i,0 ≤ d i)
    (h : ∀ i j, a i*b j ≤ c (min i j)*d (max i j)) (i j : ι) (ij : i ≤ j) :
    a i*b j + a j*b i ≤ c i*d j + c j*d i := by
  apply cross _ _ _ _ (mul_nonneg (ha _) (hb _)) (mul_nonneg (ha _) (hb _))
    (mul_nonneg (hc _) (hd _))
  · simpa [min_eq_left ij,max_eq_right ij] using h i j
  · simpa [min_eq_right ij,max_eq_left ij] using h j i
  · have hi : a i*b i ≤ c i*d i := by simpa using h i i
    have hj : a j*b j ≤ c j*d j := by simpa using h j j
    have hh := mul_le_mul hi hj (mul_nonneg (ha _) (hb _)) (mul_nonneg (hc _) (hd _))
    nlinarith only [hh]

-- Eliminate one arbitrary finite coordinate, including zero weights.
theorem marginal [Fintype ι] (a b c d : ι → ℝ)
    (ha : ∀ i,0 ≤ a i) (hb : ∀ i,0 ≤ b i) (hc : ∀ i,0 ≤ c i) (hd : ∀ i,0 ≤ d i)
    (h : ∀ i j, a i*b j ≤ c (min i j)*d (max i j)) :
    (∑ i,a i)*(∑ i,b i) ≤ (∑ i,c i)*(∑ i,d i) := by
  have step (i : ι) : a i*(∑ j,b j)+(∑ j,a j)*b i ≤ c i*(∑ j,d j)+(∑ j,c j)*d i := by
    rw [mul_sum,sum_mul,mul_sum,sum_mul,←sum_add_distrib,←sum_add_distrib]
    apply sum_le_sum
    intro j _
    rcases le_total i j with il|jl
    · exact pair a b c d ha hb hc hd h i j il
    · linarith only [pair a b c d ha hb hc hd h j i jl]
  have u := sum_le_sum (s:=univ) (fun i _ => step i)
  rw [sum_add_distrib,sum_add_distrib,←sum_mul,←mul_sum,←sum_mul,←mul_sum] at u
  linarith

-- Arbitrary nesting by adjoining a finite chain to any lattice already proved.
def Four (X : Type) [Fintype X] [Lattice X] : Prop :=
  ∀ a b c d : X → ℝ, (∀ i,0 ≤ a i) → (∀ i,0 ≤ b i) → (∀ i,0 ≤ c i) →
    (∀ i,0 ≤ d i) → (∀ i j, a i*b j ≤ c (i ⊓ j)*d (i ⊔ j)) →
    (∑ i,a i)*(∑ i,b i) ≤ (∑ i,c i)*(∑ i,d i)

theorem single [Fintype ι] : Four ι := by
  intro a b c d ha hb hc hd h
  exact marginal a b c d ha hb hc hd h

theorem extend {X : Type} [Fintype X] [Lattice X] [Fintype ι] (f : Four X) :
    Four (X × ι) := by
  intro a b c d ha hb hc hd h
  simp only [Fintype.sum_prod_type]
  apply f
  · exact fun i => sum_nonneg fun j _ => ha (i,j)
  · exact fun i => sum_nonneg fun j _ => hb (i,j)
  · exact fun i => sum_nonneg fun j _ => hc (i,j)
  · exact fun i => sum_nonneg fun j _ => hd (i,j)
  · intro i j
    exact marginal (fun u => a (i,u)) (fun v => b (j,v))
      (fun u => c (i ⊓ j,u)) (fun v => d (i ⊔ j,v))
      (fun u => ha _) (fun u => hb _) (fun u => hc _) (fun u => hd _)
      (fun u v => h (i,u) (j,v))

theorem gauss_closed (x y a b lo : ℤ) (p : lo ≤ x-a) (q : x-a ≤ lo+1)
    (r : lo ≤ y-b) (s : y-b ≤ lo+1) :
    (lo ≤ min x y - min a b ∧ min x y - min a b ≤ lo+1) ∧
    (lo ≤ max x y - max a b ∧ max x y - max a b ≤ lo+1) := by omega

def K (u : ℝ) (i j : ℤ) : ℝ :=
  if i=j then 1 else if i+1=j ∨ j+1=i then u else 0

theorem step_pos (u : ℝ) (hu : 0≤u) (i j : ℤ) : 0 ≤ K u i j := by
  unfold K
  split_ifs <;> linarith

theorem step_minor (u : ℝ) (hu : 0≤u) (ub : u≤1) (i j k l : ℤ)
    (ij : i<j) (kl : k<l) : K u i l * K u j k ≤ K u i k * K u j l := by
  have off : ∀ a b, K u a b ≠ 0 → a-1 ≤ b ∧ b ≤ a+1 := by
    intro a b h
    unfold K at h
    split_ifs at h <;> first | omega | contradiction
  have nn := mul_nonneg (step_pos u hu i k) (step_pos u hu j l)
  by_cases x : K u i l = 0
  · simpa [x] using nn
  by_cases y : K u j k = 0
  · simpa [y] using nn
  have := off i l x
  have := off j k y
  have e : k=i := by omega
  have f : l=j := by omega
  have g : j=i+1 := by omega
  subst k l j
  simp [K,show i≠i+1 by omega,show i+1≠i by omega]
  nlinarith

theorem contact_cancel (a b c d s t p : ℝ) :
    (a+s+t+p)+(b+p)-(c+s+p)-(d+t+p)=a+b-c-d := by ring
end Height
#print axioms Height.cross
#print axioms Height.pair
#print axioms Height.marginal
#print axioms Height.single
#print axioms Height.extend
#print axioms Height.gauss_closed
#print axioms Height.step_pos
#print axioms Height.step_minor
#print axioms Height.contact_cancel

namespace Height
variable {X : Type} [Fintype X] [Lattice X]

-- Decreasing functions use the product at the meet.
theorem partition (F : Four X) (p a b : X → ℝ)
    (hp : ∀ i,0 ≤ p i) (ha : ∀ i,0 ≤ a i) (hb : ∀ i,0 ≤ b i)
    (monA : Antitone a) (monB : Antitone b)
    (good : ∀ i j,p i*p j ≤ p (i ⊓ j)*p (i ⊔ j)) :
    (∑ i,p i*a i)*(∑ i,p i*b i) ≤ (∑ i,p i*a i*b i)*(∑ i,p i) := by
  apply F
  · exact fun i => mul_nonneg (hp _) (ha _)
  · exact fun i => mul_nonneg (hp _) (hb _)
  · exact fun i => mul_nonneg (mul_nonneg (hp _) (ha _)) (hb _)
  · exact hp
  intro i j
  have g : a i*b j ≤ a (i ⊓ j)*b (i ⊓ j) :=
    mul_le_mul (monA inf_le_left) (monB inf_le_right) (hb _) (ha _)
  have t := mul_le_mul (good i j) g (mul_nonneg (ha _) (hb _)) (mul_nonneg (hp _) (hp _))
  nlinarith only [t]

theorem opposite (F : Four X) (p a b : X → ℝ)
    (hp : ∀ i,0 ≤ p i) (ha : ∀ i,0 ≤ a i) (hb : ∀ i,0 ≤ b i)
    (monA : Antitone a) (monB : Monotone b)
    (good : ∀ i j,p i*p j ≤ p (i ⊓ j)*p (i ⊔ j)) :
    (∑ i,p i*a i*b i)*(∑ i,p i) ≤ (∑ i,p i*a i)*(∑ i,p i*b i) := by
  apply F
  · exact fun i => mul_nonneg (mul_nonneg (hp _) (ha _)) (hb _)
  · exact hp
  · exact fun i => mul_nonneg (hp _) (ha _)
  · exact fun i => mul_nonneg (hp _) (hb _)
  intro i j
  have g : a i*b i ≤ a (i ⊓ j)*b (i ⊔ j) :=
    mul_le_mul (monA inf_le_left) (monB le_sup_left) (hb _) (ha _)
  have t := mul_le_mul (good i j) g (mul_nonneg (ha _) (hb _)) (mul_nonneg (hp _) (hp _))
  nlinarith only [t]
end Height
#print axioms Height.partition
#print axioms Height.opposite
