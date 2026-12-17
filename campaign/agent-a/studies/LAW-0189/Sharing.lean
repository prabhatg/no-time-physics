import Std
namespace Sharing
set_option maxHeartbeats 9000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Homogeneous identities after clearing common denominators
theorem connected (x y a b : Int) :
  4*(x*a+y*b) = (x+a)*(x+a)+(y+b)*(y+b)-(x-a)*(x-a)-(y-b)*(y-b) := by poly

theorem drift (e m a b : Int) :
  (2*e+a)*(2*e+a)-(2*m+b)*(2*m+b)-4*(e*e-m*m)
  = 4*(e*a-m*b)+a*a-b*b := by poly

theorem offset (e m a : Int) :
  (2*e+a)*(2*e+a)-(2*m+a)*(2*m+a)-4*(e*e-m*m) = 4*a*(e-m) := by poly

theorem equality (x m : Int) :
  (2*x)*(2*x)-(2*m)*(2*m)=4*(x*x-m*m) := by poly

theorem accidental :
  (13:Int)*13-11*11=4*(4*4-2*2) ∧ 13≠2*4 ∧ 11≠2*2 := by decide

theorem replica (x a b : Int) :
  (x+a)*(x+a)-(b+a*a)=(x*x-b)+2*x*a := by poly

-- Atom labels are slopes in z = z0 - slope*u. Weights in units 1/8589934592.
def slow : List (Nat × Nat) :=
 [(1,2333606220),(5,3711935040),(17,1855967520),(37,572195520),(65,104902512),(101,10759232),(145,556512),(197,11968),(257,68)]
def fast : List (Nat × Nat) :=
 [(2,4407922860),(10,2783951280),(26,1096708080),(50,262256280),(82,36312408),(122,2689808),(170,92752),(226,1122),(290,2)]

def moment (k : Nat) (xs : List (Nat × Nat)) :=
  (xs.map (fun x => x.2 * x.1^k)).sum

theorem mass : moment 0 slow = 8589934592 ∧ moment 0 fast = 8589934592 := by decide
theorem support :
 slow.all (fun p => 1 ≤ p.1 && p.1 ≤ 290 && 0 < p.2) = true ∧
 fast.all (fun p => 2 ≤ p.1 && p.1 ≤ 290 && 0 < p.2) = true ∧
 slow.head? = some (1,2333606220) ∧ fast.head? = some (2,4407922860) := by decide

theorem coeff :
 (List.range 17).map (fun k => moment k slow) =
 (List.range 17).map (fun k => moment k fast) := by decide

theorem distinguish : moment 17 fast = moment 17 slow + 295232799039604140847618609643520000000 := by decide

-- Arbitrary linear combination of the checked coefficient vectors
def contract : List Int → List Nat → Int
| c::cs, x::xs => c * x + contract cs xs
| _, _ => 0
theorem equal_readings (c : List Int) :
  contract c ((List.range 17).map (fun k => moment k slow)) =
  contract c ((List.range 17).map (fun k => moment k fast)) := by rw [coeff]

theorem gap (z u : Int) (hu : 0 < u) (hz : 290*u < z) :
  0 < z-290*u ∧ z-2*u < z-u ∧ z-u < z := by omega

theorem even_winding (a b : Int) :
 ((a+b)+(a-b))*((a+b)+(a-b)) = 4*a*a := by poly
#print axioms drift
#print axioms equal_readings
#print axioms distinguish
end Sharing
