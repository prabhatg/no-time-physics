import Lean

namespace Law0079

-- Energy units 1/8 and signed momenta. No time variable.
theorem launch (b n : Int) :
    b-10*n+n+9*n=b ∧ -n+n=0 := by omega
theorem forward_catch (n : Int) :
    9*n=8*n+n ∧ -n+n=0 := by omega
theorem reflection (n : Int) :
    9*n=4*n+5*n ∧ n=2*n-n := by omega
theorem return_catch (n : Int) :
    5*n=4*n+n ∧ -n+2*n-n=0 := by omega
theorem capacity (a b c : Int) (ha : 0 ≤ a ∧ a ≤ 1)
    (hb : 0 ≤ b ∧ b ≤ 1) (hc : 0 ≤ c ∧ c ≤ 1) :
    0 ≤ 40-10*(a+b+2*c) ∧ 40-10*(a+b+2*c) ≤ 40 := by omega

-- Any finite number of disjoint settled receipts.
structure Receipt where
  debit : Int
  delivered : Int
  returned : Int
  kinetic : Int
def settled (v : Receipt) : Prop := v.debit=v.delivered+v.returned+v.kinetic

theorem rail (s r : Int) : settled ⟨10*(s+r),8*s,4*r,2*s+6*r⟩ := by
  simp [settled]; omega

theorem additive (xs : List Receipt) (h : ∀ v ∈ xs, settled v) :
    (xs.map Receipt.debit).sum=(xs.map Receipt.delivered).sum+
    (xs.map Receipt.returned).sum+(xs.map Receipt.kinetic).sum := by
  induction xs with
  | nil => simp
  | cons v vs ih =>
    have he : settled v := h v (by simp)
    have ht := ih (fun w hw => h w (by simp [hw]))
    simp only [settled] at he
    simp only [List.map_cons,List.sum_cons]
    omega

theorem order_independent {α β : Type} (f : α → α) (g : β → β) (x : α × β) :
    Prod.map f id (Prod.map id g x) = Prod.map id g (Prod.map f id x) := by rfl

-- Fixed energy with a nonzero memory gap cannot have identical complementary
-- energy records for the two local alternatives.
theorem complement_distinct (total ground excited gap : Int)
    (h : ground=total) (e : excited+gap=total) (p : 0<gap) :
    ground ≠ excited := by omega

theorem cyclic_remainder (hi lo final initial : Int) (paid : hi+initial=lo+final)
    (cyclic : final=initial) : hi=lo := by omega

-- Reduced Gaussian fractions. No division or floating evaluation.
structure G where
  re : Int
  im : Int
  den : Int

def scatter (p q n : Int) : G :=
  ⟨q*q-n*p*(n*p),2*n*p*q,q*q+n*p*(n*p)⟩
def mul (a b : G) : G :=
  ⟨a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re,a.den*b.den⟩
def eqG (a b : G) : Bool :=
  (a.re*b.den==b.re*a.den) && (a.im*b.den==b.im*a.den)
def split (a b : G) : Bool :=
  let u := a.re*b.den-b.re*a.den
  let v := a.im*b.den-b.im*a.den
  let w := a.den*b.den
  decide (0<w ∧ w*w < 1000000*(u*u+v*v))
def pairCheck (x y s : Int) : Bool :=
  let two := fun n => mul (scatter s x n) (scatter s y n)
  let one := fun n => scatter (s*(x+y)) (x*y-1) n
  eqG (two 1) (one 1) && split (two 2) (one 2) &&
    split (two 2) (mul (two 1) (two 1)) &&
    split (one 2) (mul (one 1) (one 1))

-- The two materials rescale contrast only. Covers both signs of all six pairs.
set_option maxRecDepth 4096 in
theorem matched_and_split :
    ([8,5,3] : List Int).all (fun x =>
      ([7,4] : List Int).all (fun y => pairCheck x y 1 && pairCheck x y (-1))) = true := by
  decide

theorem cancellations :
    ([8,5,3] : List Int).all (fun x =>
      ([1,2] : List Int).all (fun n =>
        eqG (mul (scatter 1 x n) (scatter (-1) x n)) ⟨1,0,1⟩)) = true := by decide

-- Environment-valued 2x2 isometry entries. Coherent zero flags imply
-- X V=V X and Z V=V Z. Z kills the off-diagonals, X identifies the diagonals.
theorem exact_rigidity {E : Type} (zero : E) (neg : E → E)
    (torsion : ∀ a, a=neg a → a=zero)
    (a b c d : E) (zx : b=neg b) (zy : c=neg c) (xx : a=d) :
    ∃ env, a=env ∧ d=env ∧ b=zero ∧ c=zero :=
  ⟨a,rfl,xx.symm,torsion b zx,torsion c zy⟩

theorem factorized_clock {E : Type} (compose : E → E → E)
    (single₁ single₂ pair large : E) (contextFree : pair=compose single₁ single₂)
    (converter : pair=large) : large=compose single₁ single₂ :=
  converter.symm.trans contextFree

-- With an unspecified simultaneous interaction the same converter
-- hypothesis permits a distinct isolated-clock prediction.
theorem contextual_failure {E : Type} (compose : E → E → E)
    (single₁ single₂ pair large : E) (shift : pair ≠ compose single₁ single₂)
    (converter : pair=large) : large ≠ compose single₁ single₂ := by
  rw [← converter]; exact shift

-- All commensurate lines, conditional on fusion compatibility for each
-- adjacent pair. The induction index labels charge, never a scheduler.
def phasePower {E : Type} (compose : E → E → E) (vac unit : E) : Nat → E
  | 0 => vac
  | n+1 => compose (phasePower compose vac unit n) unit
theorem ladder {E : Type} (compose : E → E → E) (z : Nat → E)
    (step : ∀ n, z (n+1)=compose (z n) (z 1)) (n : Nat) :
    z n=phasePower compose (z 0) (z 1) n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [step n, ih]; rfl

-- Denominator-cleared weights. Real-valued versions are also checked in Z3.
theorem two_flags (x y z : Nat) :
    max (y+z) (x+y) ≤ x+y+z ∧ x+y+z ≤ (y+z)+(x+y) := by omega
theorem third_flag (x y z : Nat) :
    (y+z)+(x+z)+(x+y)=2*(x+y+z) := by omega
theorem zero_flags (x y z : Nat) (a : y+z=0) (b : x+y=0) :
    x=0 ∧ y=0 ∧ z=0 := by omega
theorem tight_pair :
    (1+0+1 : Nat)=2 ∧ (0+1+0 : Nat)=1 ∧
    (0+1 : Nat)=(1+0) ∧ (1+0 : Nat)=(0+1) := by decide

end Law0079

namespace Law0079

-- Sharpness: every integer point inside the two-flag interval has a
-- realizing Pauli mixture, after a common denominator is chosen.
theorem attain_bounds (total a b loss : Nat) (lo₁ : a ≤ loss) (lo₂ : b ≤ loss)
    (hi₁ : loss ≤ a+b) (hi₂ : loss ≤ total) :
    ∃ w x y z : Nat, w+x+y+z=total ∧ y+z=a ∧ x+y=b ∧ x+y+z=loss := by
  exact ⟨total-loss,loss-a,a+b-loss,loss-b,by omega,by omega,by omega,by omega⟩

-- Separate calibration uncertainties from a physical failure to factor.
-- A distance upper bound suffices; no infinitesimal approximation.
theorem context_budget {E : Type} (dist : E → E → Nat)
    (triangle : ∀ a b c, dist a c ≤ dist a b + dist b c)
    (large pair isolated : E) (flag context : Nat)
    (cal : dist large pair ≤ flag) (independent : dist pair isolated ≤ context) :
    dist large isolated ≤ flag+context := by
  have h := triangle large pair isolated
  omega

-- When the common phase is unobservable, joint charge-matched branches
-- retain the phase difference. This cancellation needs no ordering of events.
theorem common_shift (a b c s : Int) :
    (a+s)+(b+s)-(c+2*s)=a+b-c := by omega

end Law0079
