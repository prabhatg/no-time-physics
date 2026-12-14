import Std
namespace Engine
variable {V I : Type}
def run (F : I → V → V) (x : V) (l : List I) := l.foldl (fun v i => F i v) x

theorem order (F : I → V → V) (comm : ∀ i j v, F i (F j v)=F j (F i v))
    {xs ys : List I} (p : xs.Perm ys) (x : V) : run F x xs=run F x ys := by
  induction p generalizing x with
  | nil => rfl
  | cons i _ ih => exact ih (F i x)
  | swap i j l => simp only [run,List.foldl_cons]; rw [comm i j x]
  | trans _ _ h g => exact (h x).trans (g x)

theorem echo (F G : V → V) (inv : ∀ x, G (F x)=x)
    (x : V) (k : Nat) :
    Nat.repeat (fun v => G (F v)) k x=x := by
  induction k with
  | zero => rfl
  | succ n ih => rw [Nat.repeat]; exact (inv _).trans ih

-- Interior steps cannot change the sign of a retained rail.
inductive Visit (a : Bool) : Nat → Bool → Prop
  | enter : Visit a 0 a
  | step {n b c} : Visit a n b → b=c → Visit a (n+1) c

theorem hold {a b : Bool} {n : Nat} (r : Visit a n b) : a=b := by
  induction r with
  | enter => rfl
  | step _ e ih => exact ih.trans e

def sgn (a : Bool) : Int := if a then -1 else 1

theorem policy (a b : Bool) :
    sgn (a ^^ b)=sgn a*sgn b := by cases a <;> cases b <;> decide

theorem honestFlip (a b : Bool) :
    sgn ((!a) ^^ b)= -sgn (a ^^ b) := by cases a <;> cases b <;> decide

theorem steer (a b s : Bool) :
    sgn (s ^^ (b ^^ (a ^^ s)))=sgn (a ^^ b) := by
  cases a <;> cases b <;> cases s <;> decide

theorem passive (a b : Bool) : (b ^^ (a ^^ a))=b := by
  cases a <;> cases b <;> decide

theorem forced (a b : Bool) : (b ^^ (a ^^ (!a)))≠b := by
  cases a <;> cases b <;> decide

def settle (s x : Int) := if x=1 then 1+s else if x=1+s then 1 else x

theorem reverse (s x : Int) : settle s (settle s x)=x := by
  unfold settle; split <;> split <;> simp_all <;> split <;> omega

theorem cost (n k r s : Int) :
    n-k+k+(1-r)+r+(1+s)+(1-s)=n+3 := by omega

theorem rotor (b : Int) : (b-1)+(-b+1)=0 := by omega

theorem pool (p q x y : Int) :
    (p*x-q*y)+(p*y-q*x)=(p-q)*(x+y) := by
  rw [Int.sub_mul,Int.mul_add,Int.mul_add];omega

theorem gear (a b x y : Int) :
    (a*x+b*y)-(a*y+b*x)=(a-b)*(x-y) := by
  rw [Int.sub_mul,Int.mul_sub,Int.mul_sub];omega

-- An unnormalized score identity extends over arbitrary partitions.
theorem aggregate (w : I → Int) (gain : I → Int) (c : Int)
    (law : ∀ i, gain i = c*w i) (l : List I) :
    (l.map gain).sum=c*(l.map w).sum := by
  induction l with
  | nil => simp
  | cons a as ih => simp only [List.map_cons,List.sum_cons,law a,ih,Int.mul_add]

theorem recurrent (load : Nat → Int) (mono : ∀ j, load j≤load (j+1))
    (step : load 0 < load 1) (n : Nat) : load 0 < load (n+1) := by
  induction n with
  | zero => exact step
  | succ i ih => exact Int.lt_of_lt_of_le ih (mono _)
end Engine
#print axioms Engine.order
#print axioms Engine.echo
#print axioms Engine.hold
#print axioms Engine.policy
#print axioms Engine.honestFlip
#print axioms Engine.steer
#print axioms Engine.passive
#print axioms Engine.forced
#print axioms Engine.reverse
#print axioms Engine.cost
#print axioms Engine.rotor
#print axioms Engine.pool
#print axioms Engine.gear
#print axioms Engine.aggregate
#print axioms Engine.recurrent

namespace Work
-- a through e are integer masses of 0..4 correct forecasts.
-- r and t bound the passive energy under two explicit permutations.
theorem certificate (a b c d e P : Int) (ha : 0≤a)
    (r : P≤4*a+3*b+d+2*e) (t : P≤4*a+3*b+c+2*e) :
    3*P ≤ 22*(a+b+c+d+e)-13*(b+2*c+3*d+4*e)+3*(2*c+6*d+12*e) := by
  omega

theorem workGain (N first second passive : Int)
    (upper : 3*passive ≤ 22*N-13*first+3*second) :
    19*first-34*N-3*second ≤ 3*(2*first-4*N-passive) := by omega

theorem single (good bad : Int) (limit : good<2*bad) :
    good-bad-bad<0 := by omega

theorem ladder (r k : Nat) (ok : k≤r) : 2*k+(2*r-2*k)=2*r := by omega
end Work
#print axioms Work.certificate
#print axioms Work.workGain
#print axioms Work.single
#print axioms Work.ladder
