import Std
namespace Metric

-- Only the laws used below. Multiplication need not commute.
structure Laws (R : Type) [Mul R] [Add R] [Sub R] [OfNat R 1] : Prop where
  assoc : ∀ a b c : R, (a*b)*c = a*(b*c)
  left : ∀ a : R, 1*a = a
  right : ∀ a : R, a*1 = a
  addL : ∀ a b c : R, (a+b)*c = a*c+b*c
  addR : ∀ a b c : R, a*(b+c) = a*b+a*c
  subL : ∀ a b c : R, (a-b)*c = a*c-b*c
  subR : ∀ a b c : R, a*(b-c) = a*b-a*c
  ac : ∀ a b : R, a+b = b+a
  strip : ∀ a b c : R, a+b-(b+c) = a-c
  pair : ∀ a b : R, (a-b)+(a+b) = a+a
  cancel : ∀ a b : R, a+a = b+b → a=b

section
variable {R : Type} [Mul R] [Add R] [Sub R] [OfNat R 1]
variable (L : Laws R)
include L

theorem factor (g f j : R) (gj : g*j=1) (jg : j*g=1) :
    (g-f)*j*(g+f)=g-f*j*f := by
  rw [L.subL, gj, L.subL, L.left, L.addR, L.assoc f j g, jg, L.right, L.strip]

theorem reverseFactor (g f j : R) (gj : g*j=1) (jg : j*g=1) :
    (g+f)*j*(g-f)=g-f*j*f := by
  rw [L.addL, gj, L.subR, L.addL, L.left, L.assoc f j g, jg, L.right,
      L.addL, L.left, L.strip]

theorem productRight (a b c d : R) (h : c*d=1) : (a*b*c)*d=a*b := by
  rw [L.assoc (a*b),h,L.right]

theorem productLeft (a b c d : R) (h : a*b=1) : a*(b*c*d)=c*d := by
  rw [← L.assoc,← L.assoc,h,L.left]

theorem inverseRight (g f j q r s : R) (gj : g*j=1) (jg : j*g=1)
    (mq : (g+f)*q=1) (mr : (g-f)*r=1) (sym : s+s=q+r) :
    (g-f*j*f)*s=1 := by
  have a : (g-f*j*f)*q=(g-f)*j := by
    rw [← factor L g f j gj jg, productRight L _ _ _ _ mq]
  have b : (g-f*j*f)*r=(g+f)*j := by
    rw [← reverseFactor L g f j gj jg, productRight L _ _ _ _ mr]
  apply L.cancel
  rw [← L.addR,sym,L.addR,a,b,← L.addL,L.pair,L.addL,gj]

theorem inverseLeft (g f j q r s : R) (gj : g*j=1) (jg : j*g=1)
    (qm : q*(g+f)=1) (rm : r*(g-f)=1) (sym : s+s=q+r) :
    s*(g-f*j*f)=1 := by
  have a : q*(g-f*j*f)=j*(g-f) := by
    rw [← reverseFactor L g f j gj jg,productLeft L _ _ _ _ qm]
  have b : r*(g-f*j*f)=j*(g+f) := by
    rw [← factor L g f j gj jg,productLeft L _ _ _ _ rm]
  apply L.cancel
  rw [← L.addL,sym,L.addL,a,b,← L.addR,L.pair,L.addR,jg]

theorem unique (a b c : R) (ab : a*b=1) (ca : c*a=1) : b=c := by
  rw [← L.left b,← ca,L.assoc,ab,L.right]

theorem pullback (g f q r s : R) (mq : (g+f)*q=1) (rm : r*(g-f)=1)
    (sym : s+s=q+r) : r*g*q = s := by
  apply L.cancel
  rw [← L.addL,← L.addR,← L.pair g f,L.addR,L.addL,rm,L.left,
      L.assoc r (g+f) q,mq,L.right,sym]
end

-- Isolate exactly what the scalar and Dirac symbols require.
theorem kernel {A : Type} (D : A → A) (z a : A) (zero : D z=z)
    (square : ∀ b, D (D b)=z → b=z) (hit : D a=z) : a=z :=
  square a (by rw [hit,zero])

theorem nilpotentMode {A : Type} (D : A → A) (z a : A) (nz : a ≠ z)
    (square : ∀ b, D (D b)=z) : ∃ b, b ≠ z ∧ D b=z := by
  by_cases h : D a = z
  · exact ⟨a,nz,h⟩
  · exact ⟨D a,h,square a⟩

theorem modeChange {A : Type} (raise lower : A → A) (a b : A)
    (inv : ∀ x, lower (raise x)=x) (h : raise a = raise b) : a=b := by
  rw [← inv a,h,inv b]

#print axioms factor
#print axioms reverseFactor
#print axioms productRight
#print axioms productLeft
#print axioms inverseRight
#print axioms inverseLeft
#print axioms unique
#print axioms pullback
#print axioms kernel
#print axioms nilpotentMode
#print axioms modeChange
end Metric
