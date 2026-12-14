import Std
namespace Residual153

-- If two paths followed by a common return have zero total in the quotient,
-- their path labels agree. Only right cancellation is needed.
theorem samePath {G : Type} [Zero G] [Add G]
    (cancel : ∀ a b c : G, a+c=b+c → a=b)
    (p q ret : G) (hp : p+ret=0) (hq : q+ret=0) : p=q :=
  cancel p q ret (hp.trans hq.symm)

-- Comparing the path to v via u and the direct choice gives a gradient.
theorem gradient {G : Type} [Zero G] [Add G]
    (cancel : ∀ a b c : G, a+c=b+c → a=b)
    (u v edge ret : G) (via : u+edge+ret=0) (direct : v+ret=0) :
    u+edge=v := samePath cancel _ _ _ via direct

-- A surviving dressed replacement forces equal residual charges.
theorem neutral {G : Type} [Zero G] [Add G]
    (right : ∀ a : G, a+0=a)
    (f h s : G) (path : f+s=h) (zero : s=0) : f=h := by
  rw [zero, right] at path
  exact path

-- Schouten test. If all rows are not jointly proportional to any nonzero
-- vector, then the projected tensor with D acting on a lepton has zero kernel.
theorem projected {K I V : Type} [Zero K] [Zero V] [Mul K]
    (u : I → I → K) (d : V → I → K)
    (span : ∀ v : I → K, (∀ i j k, u i j * v k = u i k * v j) → ∀ j, v j = 0)
    (inj : ∀ x : V, (∀ j, d x j = 0) → x = 0)
    (x : V) (van : ∀ i j k, u i j * d x k = u i k * d x j) :
    x = 0 := inj x (span (d x) van)

#print axioms samePath
#print axioms gradient
#print axioms neutral
#print axioms projected
end Residual153
