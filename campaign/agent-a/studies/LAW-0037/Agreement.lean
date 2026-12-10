import Std
namespace Agreement

-- Quadrature pairs can be arbitrary values. Inputs are independent.
theorem shared {A B V : Type} (a0 : A) (b0 : B)
    (x xr xu y z : A → B → V)
    (settingR : ∀ a b, x a b = xr a b)
    (settingU : ∀ a b, x a b = xu a b)
    (first : ∀ a b, xr a b = y a b)
    (second : ∀ a b, xu a b = z a b)
    (localA : ∀ a b b', x a b = x a b')
    (localB : ∀ a a' b, y a b = y a' b) :
    ∀ a b, x a b = x a0 b0 ∧ y a b = x a0 b0 ∧ z a b = x a0 b0 := by
  intro a b
  have xy : ∀ i j, x i j = y i j := fun i j =>
    (settingR i j).trans (first i j)
  have xz := (settingU a b).trans (second a b)
  have h : x a b = x a0 b0 := by
    calc
      x a b = x a b0 := localA a b b0
      _ = y a b0 := xy a b0
      _ = y a0 b0 := localB a a0 b0
      _ = x a0 b0 := (xy a0 b0).symm
  exact ⟨h, (xy a b).symm.trans h, xz.symm.trans h⟩

-- Composition in the order of application on vectors, no commutation within memory.
theorem doubled {M : Type} (mul : M → M → M)
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (x r u v : M) (first : mul r x = u) (second : mul u x = v) :
    mul r (mul x x) = v := by
  rw [← assoc, first, second]

theorem charge17 (n t p r u v d : Int)
    (h1 : (n+r-u)%17=0) (h2 : (n+u-v)%17=0)
    (h3 : (t+r-v)%17=0) (h4 : (t-d)%17=0) (h5 : (p+r-d)%17=0) :
    (t-2*n)%17=0 ∧ (d-2*n)%17=0 ∧ (r-(n-(p-n)))%17=0 ∧
    (u-(2*n-(p-n)))%17=0 ∧ (v-(3*n-(p-n)))%17=0 ∧
    (p+u-n-d)%17=0 ∧ (t+u-n-v)%17=0 := by omega
end Agreement
