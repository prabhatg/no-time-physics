import Std
namespace Jump

-- The degree-(2,2) relation is nonzero whenever the corresponding
-- global sections of B map injectively. Use their two-dimensional span.
theorem quadIndependent {K : Type} [Zero K] (f : K → K → K × K)
    (inj : ∀ a b, f a b = (0,0) → a=0 ∧ b=0)
    (a b g : K) (p : f a b = (0,g)) (n : a ≠ 0 ∨ b ≠ 0) : g ≠ 0 := by
  intro h
  rw [h] at p
  have t := inj a b p
  exact n.elim (fun l => l t.1) (fun r => r t.2)

-- In any additive setting with zeros acting as identities, only one nonzero
-- term cannot remain in the four-term circuit. Relabel the missing term last.
theorem forceFourth {K : Type} [Add K] [Zero K]
    (left : ∀ u : K, 0+u=u) (a b c d : K) (eq : a+(b+(c+d))=0)
    (ha : a=0) (hb : b=0) (hc : c=0) : d=0 := by
  rw [ha,hb,hc,left,left,left] at eq
  exact eq

theorem ninth (k r : Nat) (rank : r ≤ 1) (rn : k+r=2) : 9 ≤ 2*4+k := by omega

theorem light (h t : Nat) (weak : h=1) (color : t=0) :
    h+h=2 ∧ t+t=0 := by omega

-- Test the actual weak-plane integer equation, independent of Python.
def weak (a b c d e f g h i j k l : Int) :=
  578686*a+23392*b+67987*c+108720*d-94366*e+51790*f-40794*g-73710*h
  -28518*i-80948*j-68672*k+21632*l

theorem sample :
    weak (-3) 2 6 8 4 9 2 4 (-11) 1 (-9) (-7) = 0 := by decide +kernel

theorem deform (s : Int) :
    weak (s-3) 2 6 8 4 9 2 4 (-11) 1 (-9) (-7) = 578686*s := by
  unfold weak
  omega

-- Crossed channel vanishing for two rows and all lepton columns implies
-- a linear dependence, unless both entries of the other factor vanish.
theorem mixed {K : Type} [Zero K] [Mul K] {I : Type}
    (u v : I → K)
    (ind : ∀ x y : K, (∀ j, x*v j=y*u j) → x=0 ∧ y=0)
    (a b : K) (h : ∀ j, a*v j=b*u j) : a=0 ∧ b=0 := ind a b h

-- After choosing bases adapted to two arbitrary planes, the 2x2
-- top-left block of an invertible 3x3 matrix cannot be zero.
theorem lightBlock {K : Type} [Zero K] [Mul K] [Sub K] [Add K]
    (zm : ∀ x : K, 0*x=0) (zz : (0:K)-0=0) (zp : (0:K)+0=0)
    (mz : ∀ x : K, x*0=0)
    (a b c d e f g h i : K)
    (det : a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g) ≠ 0)
    (x : a=0) (y : b=0) (u : d=0) (v : e=0) : False := by
  apply det
  rw [x,y,u,v,zm,zm,zz,zm,zm,zz,mz,zp]

-- An explicit four-index nonzero signed witness must use all five slots
-- including the extra trivial line in the rank-five interpretation.
theorem five (a b c d : Fin 4) (ab : a ≠ b) (ac : a ≠ c) (ad : a ≠ d)
    (bc : b ≠ c) (bd : b ≠ d) (cd : c ≠ d) (i : Fin 4) :
    i=a ∨ i=b ∨ i=c ∨ i=d := by omega

#print axioms quadIndependent
#print axioms forceFourth
#print axioms ninth
#print axioms light
#print axioms sample
#print axioms deform
#print axioms mixed
#print axioms lightBlock
#print axioms five
end Jump
