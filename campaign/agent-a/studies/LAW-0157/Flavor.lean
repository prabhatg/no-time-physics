import Std
namespace Flavor
-- Dimension of the middle cohomology, given consecutive maps with product zero.
theorem oneClass (i d h : Nat) (r : 843 ≤ i) (s : 530 ≤ d)
    (dim : i+d+h=1374) (nonzero : 0 < h) : h=1 := by omega

-- Detection by one coordinate, once its injectivity on cohomology is proved.
theorem vanishing {A F : Type} [Zero A] [Zero F] [Mul F] [Sub F]
    (mz : ∀ a : F, a*0=0) (zz : (0:F)-0=0) (ev : A → F)
    (detect : ∀ c, ev c=0 → c=0)
    (c : A) (p r : F) (formula : ev c=p*0-r*0) : c=0 := by
  apply detect
  rw [formula,mz,mz,zz]

-- An abstract projected wedge g, third-quark plane J, and two evaluation kernels.
-- inc encodes equal finite dimensions of J and ker α.
theorem uniquePlane {G Q L F : Type} [Zero G] [Zero F] [OfNat F 1] [Mul F]
    (zero : ∀ a : F, a * 0 = 0) (unit : ∀ a : F, a * 1 = a)
    (nz : ∀ x y : F, x*y=0 → x=0 ∨ y=0)
    (α : Q → F) (β : L → F) (M : G → Q → F) (N : G → L → F)
    (J : Q → Prop) (g : G)
    (inc : (∀ j, J j → α j=0) → ∀ j, α j=0 → J j)
    (m : g ≠ 0 → ∃ j, α j=0 ∧ M g j ≠ 0)
    (n : g ≠ 0 → ∃ l, β l=0 ∧ N g l ≠ 0)
    (onto : ∃ l, β l=1)
    (silent : ∀ j, J j → ∀ l, M g j * β l = N g l * α j) : g=0 := by
  apply Classical.byContradiction
  intro hg
  obtain ⟨l,hl,hn⟩ := n hg
  have sub : ∀ j, J j → α j=0 := by
    intro j hj
    have t := silent j hj l
    rw [hl,zero] at t
    exact (nz _ _ t.symm).resolve_left hn
  obtain ⟨j,hj,hm⟩ := m hg
  obtain ⟨u,hu⟩ := onto
  have t := silent j (inc sub j hj) u
  rw [hu,unit,hj,zero] at t
  exact hm t

theorem common {P : Type} (U D E : P) (up : U=E) (down : D=E) : U=D :=
  up.trans down.symm

-- Exact arithmetic on pairs a+bω. Inputs scaled by the common 466581.
def times (x y : Int × Int) : Int × Int :=
  (x.1*y.1-x.2*y.2, x.1*y.2+x.2*y.1-x.2*y.2)
theorem Mminor :
    times (48250,-47668) (-110126,-66788) ≠
    times (-37338,-55120) (-37338,-55120) := by decide +kernel
theorem Nminor :
    times (-37732,1012) (-43338,8462) ≠
    times (81166,9826) (25420,19612) := by decide +kernel

def jump (a b c d e f g h i j k l : Int) :=
  150133*a-43394*b+12368*c-33412*d+36910*e+51424*f+24608*g+13784*h
  -16066*i+2426*j-61374*k-17390*l
theorem shape (s : Int) :
    jump (s-1288180) 300266 900798 1201064 600532 1351197 300266 600532
      (-1651463) 150133 (-1351197) (-1050931) = 150133*s := by
  unfold jump
  omega
theorem rival : jump (-2) (-1) 1 1 1 2 2 2 0 0 (-1) 0 = 0 := by decide +kernel

#print axioms oneClass
#print axioms vanishing
#print axioms uniquePlane
#print axioms common
#print axioms Mminor
#print axioms Nminor
#print axioms shape
#print axioms rival
end Flavor
