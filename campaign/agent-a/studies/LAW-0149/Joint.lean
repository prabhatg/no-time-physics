import Std
namespace Moving
-- Phase selection under simultaneous missing-coordinate rotation.
theorem eighth (w : Nat) (lo : 2 ≤ w) (hi : w ≤ 6)
    (phase : (8-w)%3=1) : w=4 := by omega
theorem seventh (w : Nat) (lo : 1 ≤ w) (hi : w ≤ 4)
    (phase : (7-w)%3=1) : w=3 := by omega
theorem extreme (w : Nat) (lo : 4 ≤ w) (hi : w ≤ 8)
    (phase : (8-w)%3=1) : w=4 ∨ w=7 := by omega
theorem velocities (b c x y : Int)
    (h : -2*c=0 ∧ 4*b=0 ∧ -10*y=0 ∧ 2*x=0) :
    b=0 ∧ c=0 ∧ x=0 ∧ y=0 := by omega

-- A minimal fragment of the scalar algebra over characteristic zero.
structure Scalars (V : Type) where
  zero : V
  one : V
  add : V → V → V
  scale : Int → V → V
  mul : V → V → V
  nontrivial : one ≠ zero
  cancel : ∀ n a, n ≠ 0 → scale n a = zero → a = zero
  zeroScale : ∀ n, scale n zero = zero
  zeroMul : ∀ a, mul zero a = zero
  addZero : ∀ a, add a zero = a
  zeroAdd : ∀ a, add zero a = a
  compose : ∀ m n a, scale m (scale n a) = scale (m*n) a

variable {V : Type} (s : Scalars V)
-- dp7 may more generally have two parts of Euler weights 1 and 2, both zero.
theorem stationary (h g d1 d2 : V) (u : d1=s.zero) (v : d2=s.zero)
    (identity : s.add h (s.add d1 (s.scale 2 d2)) = s.scale 3 (s.add d1 d2))
    (row : s.add g h = s.zero) : g=s.zero := by
  rw [u, v, s.zeroScale, s.addZero, s.addZero, s.zeroScale] at identity
  rw [identity, s.addZero] at row
  exact row

theorem radial (T S p8 g H d1 d2 R : V) (u : d1=s.zero) (v : d2=s.zero)
    (identity : s.add H (s.add d1 (s.scale 2 d2)) = s.scale 3 (s.add d1 d2))
    (row : s.add g H = s.zero)
    (euler : s.scale 4 p8 = s.add g (s.scale 54 T))
    (gradT : s.scale 2 (s.mul T S) = s.scale (-18) s.one)
    (chain : R = s.scale 8 p8) : R = s.scale 108 T ∧ R ≠ s.zero := by
  have hg := stationary s H g d1 d2 u v identity row
  rw [hg, s.zeroAdd] at euler
  have r := congrArg (s.scale 2) euler
  rw [s.compose, s.compose] at r
  have eq : R = s.scale 108 T := chain.trans r
  refine ⟨eq, ?_⟩
  intro bad
  rw [eq] at bad
  have t0 := s.cancel 108 T (by decide) bad
  rw [t0, s.zeroMul, s.zeroScale] at gradT
  exact s.nontrivial (s.cancel (-18) _ (by decide) gradT.symm)

theorem fixed (T : V) (cube : s.scale 2 (s.mul (s.mul T T) T) = s.scale (-27) s.one) :
    s.mul T T ≠ s.zero := by
  intro bad
  rw [bad, s.zeroMul, s.zeroScale] at cube
  exact s.nontrivial (s.cancel (-27) _ (by decide) cube.symm)

#print axioms seventh
#print axioms eighth
#print axioms extreme
#print axioms velocities
#print axioms stationary
#print axioms radial
#print axioms fixed
end Moving
