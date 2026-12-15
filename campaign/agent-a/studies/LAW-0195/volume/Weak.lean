import Std
namespace Box
-- Positive scalar algebra. Take F as nonnegative reals, y=γ*score,
-- u=1-gR0, v=1-gR2, a=(T+sqrt(T²−x0))/(2T),
-- b=(T+sqrt(T²−x2))/(2T). All four factors lie in [s,1].
-- The same proof applies with swapped u,v and other a,b to γhat²/γ².
theorem sandwich {F : Type} [Mul F] [LE F] [OfNat F 1]
    (mul : ∀ {a b c d : F}, a ≤ b → c ≤ d → a*c ≤ b*d)
    (unit : ∀ a : F, a*1=a)
    (tr : ∀ {a b c : F}, a ≤ b → b ≤ c → a ≤ c)
    (refl : ∀ a : F, a ≤ a)
    (s u v a b y : F)
    (hu : s ≤ u ∧ u ≤ 1) (hv : s ≤ v ∧ v ≤ 1)
    (ha : s ≤ a ∧ a ≤ 1) (hb : s ≤ b ∧ b ≤ 1)
    (eq : y*(v*b) = u*a) :
    s*s ≤ y ∧ y*(s*s) ≤ 1 := by
  have V := mul hv.2 hb.2
  have U := mul hu.2 ha.2
  rw [unit] at V U
  constructor
  · have h := mul (refl y) V
    rw [eq, unit] at h
    exact tr (mul hu.1 ha.1) h
  · have h := mul (refl y) (mul hv.1 hb.1)
    rw [eq] at h
    exact tr h U

-- ε argument using explicit scalar order properties. d(t) is a
-- sufficient positive coupling cutoff, lm(t) = 1−t, pick(ε) = min(.01,ε/4).
theorem weak {F : Type} [Mul F] [LE F] [LT F] [Zero F] [OfNat F 1]
    (mul : ∀ {a b c d : F}, a ≤ b → c ≤ d → a*c ≤ b*d)
    (unit : ∀ a : F, a*1=a)
    (tr : ∀ {a b c : F}, a ≤ b → b ≤ c → a ≤ c)
    (refl : ∀ a : F, a ≤ a)
    (y d lm pick : F → F) (close : F → F → Prop)
    (hp : ∀ e, 0 < e → 0 < d (pick e))
    (eps : ∀ e z, 0 < e → let s := lm (pick e);
                             s*s ≤ z → z*(s*s) ≤ 1 → close z e)
    (controls : ∀ e g, 0 < e → 0 < g → g < d (pick e) →
      let s := lm (pick e)
      ∃ u v a b : F, (s ≤ u ∧ u ≤ 1) ∧ (s ≤ v ∧ v ≤ 1) ∧
        (s ≤ a ∧ a ≤ 1) ∧ (s ≤ b ∧ b ≤ 1) ∧ y g*(v*b)=u*a) :
    ∀ e, 0 < e → ∃ δ, 0 < δ ∧ ∀ g, 0 < g → g < δ → close (y g) e := by
  intro e he
  refine ⟨d (pick e), hp e he, ?_⟩
  intro g hg hd
  obtain ⟨u,v,a,b,hu,hv,ha,hb,eq⟩ := controls e g he hg hd
  have h := sandwich mul unit tr refl (lm (pick e)) u v a b (y g) hu hv ha hb eq
  exact eps e (y g) he h.1 h.2

#print axioms sandwich
#print axioms weak
end Box
