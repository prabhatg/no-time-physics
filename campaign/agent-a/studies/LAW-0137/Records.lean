import Std
open Std.Internal
namespace Records
set_option maxRecDepth 50000
set_option maxHeartbeats 6000000

-- Unnormalized spectral trace and determinant in common integer subunits at Q=1,4,9.
def tr (s g Q : Int) := s*Q+g
def det (p r t Q : Int) := p*(Q*Q)+r*Q+t
theorem slope (s g : Int) : tr s g 4-tr s g 1=3*s := by
  unfold tr; omega
theorem intercept (s g : Int) : 4*tr s g 1-tr s g 4=3*g := by
  unfold tr; omega
theorem identify (s g u h : Int) (a : tr s g 1=tr u h 1) (b : tr s g 4=tr u h 4) :
    s=u ∧ g=h := by unfold tr at *; omega
theorem blind (s g d : Int) : tr (s-d) (g+d) 1=tr s g 1 := by
  unfold tr; omega
theorem second (s g d : Int) : tr (s-d) (g+d) 4=tr s g 4-3*d := by
  unfold tr; omega
theorem third (s g d : Int) : tr (s-d) (g+d) 9=tr s g 9-8*d := by
  unfold tr; omega
theorem predictThird (s g : Int) : 3*tr s g 9=8*tr s g 4-5*tr s g 1 := by
  unfold tr; omega
theorem product (p r t : Int) : 5*det p r t 1-8*det p r t 4+3*det p r t 9=120*p := by
  unfold det; omega
theorem productUnique (p r t a b c : Int)
    (h : det p r t 1=det a b c 1) (k : det p r t 4=det a b c 4)
    (j : det p r t 9=det a b c 9) : p=a ∧ r=b ∧ t=c := by
  unfold det at *; omega
theorem dispersion (d : Int) :
    det d (-5*d) (4*d) 1=0 ∧ det d (-5*d) (4*d) 4=0 ∧
    det d (-5*d) (4*d) 9=40*d := by unfold det; omega
theorem gap (s a b e : Int) (p : 2*e<b-a) (h : s≤a+e) : s<b-e := by omega
theorem extrapolateError (x y e : Int) (h : -e≤x ∧ x≤e) (k : -e≤y ∧ y≤e) :
    -13*e≤8*y-5*x ∧ 8*y-5*x≤13*e := by omega

-- General count bound for arbitrary unknown phase in [0,p), monotone crossings.
theorem crossings (d p phi n : Int) (h : 0≤phi ∧ phi<p)
    (a : n*p≤d+phi) (b : d+phi<n*p+p) : -p<n*p-d ∧ n*p-d<p := by omega
theorem noAlias (a b p : Nat) (ha : a<p) (hb : b<p) (h : a%p=b%p) : a=b := by
  rwa [Nat.mod_eq_of_lt ha,Nat.mod_eq_of_lt hb] at h
theorem sumLoss (a b d : Int) : a+b=(a+d)+(b-d) := by omega
theorem gateBound (ticks : Nat) (h : ticks≤2*1048576) : ticks<2^22 := by omega
theorem gateBits : 2^20 ≤ (1048576:Nat) ∧ 1048576 < 2^21 := by decide

-- Reversible modular counters in Z/pZ.
def bump (x p : Nat) := (x+1)%p
def undo (x p : Nat) := (x+p-1)%p
theorem inverse (x p : Nat) (h : x<p) : undo (bump x p) p=x := by
  unfold undo bump
  by_cases h' : x+1=p
  · rw [h', Nat.mod_self]; simp only [Nat.zero_add]
    rw [Nat.mod_eq_of_lt (by omega : p-1<p)]; omega
  · rw [Nat.mod_eq_of_lt (by omega : x+1<p)]
    rw [show x+1+p-1=x+p by omega, Nat.add_mod_right, Nat.mod_eq_of_lt h]
theorem commute (a b p : Nat) :
    (bump a p,bump b p)=(Prod.map (fun x => bump x p) id
      (Prod.map id (fun x => bump x p) (a,b))) := by rfl

def err (e : Rat) := 2*e*(4+e)
theorem analog : err (1/(50*1048576)) < 16/100000000 := by decide
theorem countOnly : err (1/1048576) < 8/1000000 := by decide
theorem disjoint : (2:Rat)*(8/1000000)<3/40000 ∧ (2:Rat)*(8/1000000)<8/90000 := by decide
theorem higher : (2:Rat)*(8/1000000)<40/(9*100000) := by decide

#print axioms slope
#print axioms intercept
#print axioms identify
#print axioms blind
#print axioms second
#print axioms third
#print axioms predictThird
#print axioms product
#print axioms productUnique
#print axioms dispersion
#print axioms gap
#print axioms extrapolateError
#print axioms crossings
#print axioms noAlias
#print axioms sumLoss
#print axioms gateBound
#print axioms gateBits
#print axioms inverse
#print axioms commute
#print axioms analog
#print axioms countOnly
#print axioms disjoint
#print axioms higher
end Records
