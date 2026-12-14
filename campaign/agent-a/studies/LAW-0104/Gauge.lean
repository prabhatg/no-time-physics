import Std
namespace Gauge

-- Z2 at a vertex. A flips the matter bit and one incident edge.
def parity (m a b c : Bool) := ((m ^^ a) ^^ b) ^^ c
theorem transport (m a b c : Bool) :
    parity (!m) (!a) b c = parity m a b c := by
  cases m <;> cases a <;> cases b <;> cases c <;> decide
theorem closedLoop (m a b c : Bool) :
    parity m (!a) (!b) c = parity m a b c := by
  cases m <;> cases a <;> cases b <;> cases c <;> decide
theorem uniqueMatter (m a b c g : Bool) :
    parity m a b c = g ↔ m = parity g a b c := by
  cases m <;> cases a <;> cases b <;> cases c <;> cases g <;> decide

-- Abstract row rules. Equality and cancellation in the appropriate coefficient domain.
theorem singleton {A : Type} (f : A → A) (z x : A)
    (cancel : ∀ u v, f u = f v → u=v) (row : f x = f z) : x=z := cancel _ _ row
theorem pair {A : Type} (f : A → A) (x y : A)
    (cancel : ∀ u v, f u = f v → u=v) (row : f x = f y) : x=y := cancel _ _ row
theorem zeroRow (a x : Int) (ha : a≠0) (h : a*x=0) : x=0 :=
  (Int.mul_eq_zero.mp h).resolve_left ha
theorem sameRatio (a x y : Int) (ha : a≠0) (h : a*(x-y)=0) : x=y := by
  have := zeroRow a _ ha h
  omega

-- Two overlapping supports of diameter at most one contributing to a selected output.
theorem collar (a b p q v c : Int)
    (h : a≤p ∧ p≤a+1) (j : b≤p ∧ p≤b+1)
    (out : (a≤q ∧ q≤a+1) ∨ (b≤q ∧ q≤b+1))
    (inside : c-1≤q ∧ q≤c+3)
    (word : (a≤v ∧ v≤a+1) ∨ (b≤v ∧ v≤b+1)) :
    c-3≤v ∧ v≤c+5 := by omega

theorem padded (v c w : Int) (bound : c-3≤v ∧ v≤c+5)
    (near : v-2≤w ∧ w≤v+2) : c-5≤w ∧ w≤c+7 := by omega

theorem inductionOnColumns (L : Nat) (done : Nat → Prop)
    (step : ∀ c, c ≤ L → (∀ i, i < c → done i) → done c) :
    ∀ c, c ≤ L → done c := by
  intro c
  induction c using Nat.strongRecOn with
  | ind c ih =>
    intro h
    exact step c h (fun i hi => ih i hi (by omega))

theorem rankOne (n r d : Nat) (sum : r+d=n) (minor : r+1≥n) (h : d>0) :
    d=1 := by omega

-- Spectator independence on every accessible natural energy increment.
theorem affine (f : Nat → Int) (indep : ∀ x y, f (x+y)-f y=f x-f 0)
    (n : Nat) : f n=f 0+(n:Int)*(f 1-f 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := indep 1 n
    rw [Nat.add_comm] at h
    rw [Int.natCast_succ,Int.add_mul,Int.one_mul]
    omega

theorem shift (x y : Int) :
    (x+y)*(x+y)-x*x-y*y=2*(x*y) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_comm y x]
  omega

inductive Connected {A : Type} (flip : A → A → Prop) (a : A) : A → Prop where
  | base : Connected flip a a
  | step {b c : A} : Connected flip a b → flip b c → Connected flip a c

theorem chargeLabels {A B : Type} (flip : A → A → Prop)
    (f : A → B) (one : ∀ a b, flip a b → f a=f b)
    {a b : A} (h : Connected flip a b) : f a=f b := by
  induction h with
  | base => rfl
  | step _ e ih => exact ih.trans (one _ _ e)

theorem hiddenFlow (a b D : Int) (hD : D ≠ 0)
    (eq : D*(a*b-1)=0) : a*b=1 := by
  have := zeroRow D _ hD eq
  omega
theorem energySplit (q l : Int) : q*l+(1-q)*l=l := by
  rw [Int.sub_mul,Int.one_mul];omega
theorem nullRedshift (z b v : Int) (h : z=b+v) :
    z*(b-v)=b*b-v*v := by
  rw [h,Int.add_mul,Int.mul_sub,Int.mul_sub,Int.mul_comm v b];omega
-- Two independent positive velocity products must close separately.
theorem twoFlows (a b c d x y : Int) (hx : x≠0) (hy : y≠0)
    (allData : ∀ m n : Int, m*(a*b-1)+n*(c*d-1)=0) :
    a*b=1 ∧ c*d=1 := by
  have h := allData x 0
  have g := allData 0 y
  simp only [Int.zero_mul,Int.add_zero,Int.zero_add] at h g
  exact ⟨hiddenFlow _ _ _ hx h,hiddenFlow _ _ _ hy g⟩

#print axioms transport
#print axioms closedLoop
#print axioms uniqueMatter
#print axioms singleton
#print axioms pair
#print axioms zeroRow
#print axioms sameRatio
#print axioms collar
#print axioms padded
#print axioms inductionOnColumns
#print axioms rankOne
#print axioms affine
#print axioms shift
#print axioms chargeLabels
#print axioms hiddenFlow
#print axioms energySplit
#print axioms nullRedshift
#print axioms twoFlows
end Gauge
