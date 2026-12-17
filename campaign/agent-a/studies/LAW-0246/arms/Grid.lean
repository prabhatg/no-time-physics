import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Arms

variable {K : Type} [Field K]

-- Difference with a shifted quadratic carrier. The shift changes its
-- argument by t and multiplies its carrier by u. The filter subtracts v.
structure Jet (K : Type) where
  a : K
  b : K
  c : K

def step (t u v : K) (p : Jet K) : Jet K :=
  ⟨(u-v)*p.a, (u-v)*p.b+2*u*t*p.a,
   (u-v)*p.c+u*t*p.b+u*t^2*p.a⟩

def ev (p : Jet K) (x : K) := p.a*x^2+p.b*x+p.c

theorem shift (p : Jet K) (t u v x : K) :
    ev (step t u v p) x = u * ev p (x+t) - v * ev p x := by
  unfold step ev
  dsimp
  ring

theorem erase (p : Jet K) (t u : K) :
    step t u u (step t u u (step t u u p)) = (⟨0,0,0⟩ : Jet K) := by
  simp [step]

theorem keep (p : Jet K) (t u v : K) (h : u ≠ v)
    (hp : p.a ≠ 0 ∨ p.b ≠ 0 ∨ p.c ≠ 0) :
    (step t u v p).a ≠ 0 ∨ (step t u v p).b ≠ 0 ∨ (step t u v p).c ≠ 0 := by
  have hh := sub_ne_zero.mpr h
  by_cases ha : p.a = 0
  · by_cases hb : p.b = 0
    · simp [step,ha,hb,hh,hp.resolve_left (not_not.mpr ha) |>.resolve_left (not_not.mpr hb)]
    · exact Or.inr (Or.inl (by simp [step,ha,hh,hb]))
  · exact Or.inl (mul_ne_zero hh ha)

theorem resonant (p : Jet K) (t : K) :
    step t 1 1 (step t 1 1 p) = (⟨0,0,2*t^2*p.a⟩ : Jet K) := by
  simp [step]
  ring

theorem baseline (x t u : K) :
    ((x+2*t+2*u)^4-2*(x+t+2*u)^4+(x+2*u)^4)
    -2*((x+2*t+u)^4-2*(x+t+u)^4+(x+u)^4)
    +((x+2*t)^4-2*(x+t)^4+x^4) = 24*t^2*u^2 := by ring

-- Lists of filters applied to a zero sum. Each f i is an observable
-- response, each g i its remaining polynomial. Axes are chosen per rival.
variable {ι X : Type}

def filt (S : X → X) (v : K) (g : X → K) (x : X) := g (S x) - v*g x

theorem addFilter (s : Finset ι) (g : ι → X → K) (S : X → X) (v : K)
    (h : ∀ x, ∑ i ∈ s, g i x = 0) :
    ∀ x, ∑ i ∈ s, filt S v (g i) x = 0 := by
  intro x
  simp [filt,Finset.sum_sub_distrib,← Finset.mul_sum,h]

noncomputable def chain (S : ι → X → X) (v : ι → K) :
    List ι → (X → K) → X → K
  | [], g => g
  | i::is, g => filt (S i) (v i) (filt (S i) (v i)
                  (filt (S i) (v i) (chain S v is g)))

theorem zeroChain (s : Finset ι) (g : ι → X → K) (S : ι → X → X) (v : ι → K)
    (h : ∀ x, ∑ i ∈ s, g i x = 0) (l : List ι) :
    ∀ x, ∑ i ∈ s, chain S v l (g i) x = 0 := by
  induction l with
  | nil => exact h
  | cons i is ih =>
    exact addFilter s _ (S i) (v i) (addFilter s _ (S i) (v i) (addFilter s _ (S i) (v i) ih))

def live (p : Jet K) := p.a ≠ 0 ∨ p.b ≠ 0 ∨ p.c ≠ 0

def jets (t u v : ι → K) : List ι → Jet K → Jet K
  | [], p => p
  | i::is, p => step (t i) (u i) (v i) (step (t i) (u i) (v i)
                  (step (t i) (u i) (v i) (jets t u v is p)))

theorem survives (p : Jet K) (t u v : ι → K) (l : List ι)
    (h : ∀ i ∈ l, u i ≠ v i) (hp : live p) : live (jets t u v l p) := by
  induction l with
  | nil => exact hp
  | cons i is ih =>
    have hh := h i (by simp)
    exact keep _ _ _ _ hh (keep _ _ _ _ hh (keep _ _ _ _ hh
      (ih (fun j hj => h j (by simp [hj])))))

theorem killed (p : Jet K) (t u v : ι → K) (l : List ι)
    (i : ι) (hi : i ∈ l) (h : u i = v i) :
    jets t u v l p = (⟨0,0,0⟩ : Jet K) := by
  induction l with
  | nil => simp at hi
  | cons j js ih =>
    rcases List.mem_cons.mp hi with rfl|hij
    · simp only [jets,h,erase]
    · simp [jets,ih hij,step]

theorem scale (L M s d : K) (hs : s ≠ 0) :
    (s*L)/(s*M) = L/M ∧ (d/s^4)*(s*L)^4 = d*L^4 := by
  constructor
  · exact mul_div_mul_left L M hs
  · field_simp
    ring


theorem transport (p : Jet K) (t u v : ι → K) (S : ι → X → X) (c d : X → K)
    (hc : ∀ i x, c (S i x) = u i * c x)
    (hd : ∀ i x, d (S i x) = d x + t i) (l : List ι) (x : X) :
    chain S v l (fun y => c y * ev p (d y)) x =
      c x * ev (jets t u v l p) (d x) := by
  induction l generalizing x with
  | nil => rfl
  | cons i is ih =>
    simp only [chain,filt,ih,hc,hd,jets,shift]
    ring

theorem three [CharZero K] (p : Jet K) (t x : K) (ht : t ≠ 0)
    (h0 : ev p x = 0) (h1 : ev p (x+t) = 0) (h2 : ev p (x+t+t) = 0) : ¬ live p := by
  have hh : ev (step t 1 1 (step t 1 1 p)) x = 0 := by
    simp only [shift,h0,h1,h2]
    ring
  rw [resonant] at hh
  have ha : p.a = 0 := by simpa [ev,ht] using hh
  have hb : p.b = 0 := by
    have hk : p.b * t = 0 := by
      calc
        p.b * t = ev p (x+t) - ev p x := by simp [ev,ha];ring
        _ = 0 := by rw [h1,h0,sub_self]
    exact (mul_eq_zero.mp hk).resolve_right ht
  have hc : p.c = 0 := by simpa [ev,ha,hb] using h0
  simp [live,ha,hb,hc]

theorem separate [CharZero K] (s : Finset ι) (a : ι) (ha : a ∈ s)
    (S : ι → X → X) (t v : ι → K) (u : ι → ι → K) (p : ι → Jet K)
    (c : ι → X → K) (d : X → K)
    (hc : ∀ j i x, c j (S i x) = u j i * c j x)
    (hd : ∀ i x, d (S i x) = d x + t i)
    (hca : ∀ x, c a x ≠ 0) (x : X) (i : ι) (ht : t i ≠ 0)
    (l : List ι) (hl : ∀ j ∈ s, j ≠ a → j ∈ l)
    (hv : ∀ j, u j j = v j) (hu : ∀ j ∈ l, u a j ≠ v j)
    (hz : ∀ y, ∑ j ∈ s, c j y * ev (p j) (d y) = 0) : ¬ live (p a) := by
  have h (y : X) : ev (jets t (u a) v l (p a)) (d y) = 0 := by
    have H := zeroChain s (fun j z => c j z * ev (p j) (d z)) S v hz l y
    rw [Finset.sum_eq_single_of_mem a ha] at H
    · rw [transport _ _ _ _ _ _ _ (hc a) hd] at H
      exact (mul_eq_zero.mp H).resolve_left (hca y)
    · intro j hj hj'
      rw [transport _ _ _ _ _ _ _ (hc j) hd,killed _ _ _ _ _ j (hl j hj hj') (hv j)]
      simp [ev]
  have h1 := h (S i x)
  have h2 := h (S i (S i x))
  rw [hd] at h1
  rw [hd,hd] at h2
  exact fun hp => three _ _ _ ht (h x) h1 h2 (survives _ _ _ _ _ hu hp)

end Arms
#print axioms Arms.shift
#print axioms Arms.erase
#print axioms Arms.keep
#print axioms Arms.resonant
#print axioms Arms.baseline
#print axioms Arms.zeroChain
#print axioms Arms.survives
#print axioms Arms.killed
#print axioms Arms.scale
#print axioms Arms.separate
