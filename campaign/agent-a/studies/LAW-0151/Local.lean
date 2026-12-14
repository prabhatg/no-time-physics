import Std
namespace Local151
variable {K V : Type} [Zero K] [Zero V]
def onto {A B : Type} (f : A → B) := ∀ y, ∃ x, f x = y
def inj {A B : Type} (f : A → B) := ∀ x y, f x = f y → x = y
def unit {A B : Type} (f : A → B) := inj f ∧ onto f
theorem bothOrNeither (scale : K → V → V)
    (atZero : ∀ x, scale 0 x = 0)
    (invert : ∀ k, k ≠ 0 → unit (scale k))
    (u : V → V) (hu : unit u) (lam : K) :
    (∀ x, scale lam (u x) = 0) ∨ unit (fun x => scale lam (u x)) := by
  by_cases h : lam = 0
  · left
    intro x
    rw [h,atZero]
  · right
    obtain ⟨one,all⟩ := invert lam h
    constructor
    · intro x y e
      exact hu.1 x y (one _ _ e)
    · intro y
      obtain ⟨z,hz⟩ := all y
      obtain ⟨x,hx⟩ := hu.2 z
      exact ⟨x,by simp [hx,hz]⟩

theorem noSingleImage (f : V → V)
    (both : (∀ x, f x = 0) ∨ unit f)
    (live : ∃ x, f x ≠ 0) (lost : ∃ y, ∀ x, f x ≠ y) : False := by
  rcases both with h|h
  · obtain ⟨x,hx⟩ := live
    exact hx (h x)
  · obtain ⟨y,hy⟩ := lost
    obtain ⟨x,hx⟩ := h.2 y
    exact hy x hx

theorem isoFromExact (A B C D : Type) [Zero B] [Zero C] [Zero D]
    (left : A → B) (f : B → C) (right : C → D)
    (vanishL : ∀ a, left a = 0) (vanishR : ∀ c, right c = 0)
    (kernel : ∀ b, f b = 0 → ∃ a, left a = b)
    (image : ∀ c, right c = 0 → ∃ b, f b = c) :
    (∀ b, f b = 0 → b = 0) ∧ onto f := by
  constructor
  · intro b hb
    obtain ⟨a,ha⟩ := kernel b hb
    exact ha.symm.trans (vanishL a)
  · exact fun c => image c (vanishR c)

theorem noReturn (s21 s42 s52 s43 s53 : Nat)
    (cut1 : s21 = 0) (cut2 : s21 = s42+s52) (cut3 : s43+s53 = 0) :
    s21+s42+s52+s43+s53=0 := by omega

theorem deadMinor (f : Fin 3 → Fin 3)
    (nonzero : ∀ i, i.val = 0 ∨ (f i).val = 0)
    (perm : inj f) : False := by
  have a := nonzero 1
  have b := nonzero 2
  have same : f 1 = f 2 := by
    apply Fin.ext
    simp at a b
    omega
  exact (by decide : (1 : Fin 3) ≠ 2) (perm _ _ same)

theorem dimensions (m r : Nat) (total : m + r = 5) (nonzeroMinor : 4 ≤ r) :
    m ≤ 1 ∧ ¬ (3 ≤ m) := by omega

theorem orders (mu m det : Nat) (first : mu = m) (both : mu + det = 2*m) :
    mu = det := by omega

theorem chargeBalance (p q : Nat) (h : 5*p=5*q) : p=q := by omega
theorem knownShapes (sections poly aut : Nat) (n : sections=42)
    (p : poly + 1 = sections) (a : aut=21) :
    sections-aut=21 ∧ poly-aut=20 := by omega

#print axioms bothOrNeither
#print axioms noSingleImage
#print axioms isoFromExact
#print axioms noReturn
#print axioms deadMinor
#print axioms dimensions
#print axioms orders
#print axioms chargeBalance
#print axioms knownShapes
end Local151

namespace Exchange151
-- In a basis with baryon plane e0,e1 the second component is -G00.
-- Three independent Q directions are enough to retain an injective restriction.
theorem preserved {K : Type} [Zero K] [Mul K]
    (domain : ∀ a b : K, a ≠ 0 → b ≠ 0 → a*b ≠ 0)
    (g : K) (hg : g ≠ 0) (v : Fin 3 → K)
    (erase : ∀ i, g * v i = 0) : ∀ i, v i = 0 := by
  intro i
  by_cases h : v i = 0
  · exact h
  · exact False.elim (domain g (v i) hg h (erase i))

theorem noLeptonPlane (rank nullity : Nat)
    (bound : 3 ≤ rank) (dim : rank+nullity=5) (hide : nullity ≥ 3) :
    False := by omega

theorem colorRunning (p q d : Nat) (hp : 4 ≤ p) (hq : 4 ≤ q) :
    12 ≤ 2*p+q+d := by omega

#print axioms preserved
#print axioms noLeptonPlane
#print axioms colorRunning
end Exchange151
