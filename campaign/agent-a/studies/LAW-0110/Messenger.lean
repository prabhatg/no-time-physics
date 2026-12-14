import Std
namespace Messenger

-- A nearest-neighbor rule can carry the previous layer in the node type.
variable {S : Type}
def layer (op : Int → S → S → S → S) (u : Int → S) (x : Int) :=
    op x (u (x-1)) (u x) (u (x+1))
def step (op : Int → S → S → S → S) (u : Int → S) : Nat → Int → S
  | 0 => u
  | n+1 => layer op (step op u n)
theorem cone (op : Int → S → S → S → S) (u v : Int → S) (n : Nat) (x : Int)
    (matchAt : ∀ y, x-(n:Int) ≤ y → y ≤ x+n → u y=v y) :
    step op u n x = step op v n x := by
  induction n generalizing x with
  | zero => exact matchAt x (by omega) (by omega)
  | succ n ih =>
    simp only [step,layer]
    rw [ih (x-1) (by intro y a b; apply matchAt <;> omega),
        ih x (by intro y a b; apply matchAt <;> omega),
        ih (x+1) (by intro y a b; apply matchAt <;> omega)]

theorem noSignal (t a b r : Int) (left : a ≤ 9*r) (right : 23*r ≤ b)
    (early : t < 14*r) : t < b-a := by omega
theorem continuedZero (t d : Int) (outside : t ≤ d) : max 0 (t-d) = 0 := by omega
theorem supportSum (a b : Int) (sep : a*b=0) :
    (a+b)*(a+b)=a*a+b*b := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_comm b a,sep]
  omega

theorem completedSquare (a b : Int) : (a-b)*(a-b)=a*a-2*(a*b)+b*b := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm b a]
  omega
theorem reversal (a b : Int) :
    (a+b)*(a+b)-(a-b)*(a-b)=4*(a*b) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_comm b a]
  omega

theorem stress (r l : Int) :
    (r+l)*(r+l)+(l-r)*(l-r)=2*(r*r+l*l) := by
  simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.mul_comm l r]
  omega
theorem current (r l : Int) : (r+l)*(r-l)=r*r-l*l := by
  simp only [Int.add_mul,Int.mul_sub,Int.mul_comm l r]
  omega
theorem equalEnergy (r l : Int) : r*r+l*l=l*l+r*r := by omega
theorem fluxSwap (r l : Int) : r*r-l*l= -(l*l-r*r) := by omega

-- The time-centered stencil kinetic change is exactly balanced by edge work.
theorem halfStep (a b c f : Int) (update : c-b=b-a+f) :
    (c-b)*(c-b)-(b-a)*(b-a) = f*(c-a) := by
  have e : f=(c-b)-(b-a) := by omega
  rw [e]
  calc
    _ = ((c-b)+(b-a))*((c-b)-(b-a)) := (current (c-b) (b-a)).symm
    _ = _ := by rw [Int.mul_comm ((c-b)+(b-a))]; congr 1; omega

def net (j : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => net j n + (j n-j (n+1))
theorem ledger (j : Nat → Int) (n : Nat) : net j n=j 0-j n := by
  induction n with
  | zero => simp [net]
  | succ n ih => rw [net,ih];omega

theorem preload (m f a b : Int) (eq : m=f+a+b) : m-a-b=f := by omega
theorem matchedMix (w u p q n t : Int) (norm : w+u=n)
    (cal : (w-u)*p=n*t) :
    w*(q+p)+u*(q-p)=n*(q+t) := by
  have e : w*q+u*q=n*q := by rw [← Int.add_mul, norm]
  rw [Int.sub_mul] at cal
  simp only [Int.mul_add,Int.mul_sub]
  omega

theorem branchSpread (k a b : Int) :
    (k+a)*(k+a)-(k+b)*(k+b)=(a-b)*(2*k+a+b) := by
  simp only [Int.mul_add, Int.add_mul,Int.sub_mul,Int.mul_comm k a,
    Int.mul_comm k b,Int.mul_comm b a,Int.mul_assoc,Int.mul_left_comm a 2,Int.mul_left_comm b 2]
  omega

theorem labelCorrection (p q d r : Int) (relation : p=q+d) :
    p*r-q*r=d*r := by rw [relation,Int.add_mul];omega

-- Once the branch activation record is orthogonal all cross terms vanish.
theorem traceRecord (f : Nat → Int) (n : Nat)
    (h : ∀ i, i<n → f i=0) : ((List.range n).map f).sum=0 := by
  have lemma0 : ∀ l : List Nat, (∀ i ∈ l, f i=0) → (l.map f).sum=0 := by
    intro l
    induction l with
    | nil => simp
    | cons x xs ih =>
      intro a
      have b:=ih (by intro i hi; exact a i (by simp [hi]))
      simp [a x (by simp), b]
  exact lemma0 _ (by intro i hi; exact h i (List.mem_range.mp hi))
#print axioms cone
#print axioms noSignal
#print axioms continuedZero
#print axioms supportSum
#print axioms completedSquare
#print axioms reversal
#print axioms stress
#print axioms current
#print axioms equalEnergy
#print axioms fluxSwap
#print axioms halfStep
#print axioms ledger
#print axioms preload
#print axioms matchedMix
#print axioms branchSpread
#print axioms labelCorrection
#print axioms traceRecord
end Messenger

namespace Correlations
theorem localBound (a b p q : Int) (ha : a=1 ∨ a= -1) (hb : b=1 ∨ b= -1)
    (hp : p=1 ∨ p= -1) (hq : q=1 ∨ q= -1) :
    -2 ≤ a*(p+q)+b*(p-q) ∧ a*(p+q)+b*(p-q) ≤ 2 := by
  rcases ha with ha|ha <;> rcases hb with hb|hb <;>
    rcases hp with hp|hp <;> rcases hq with hq|hq <;>
    subst a <;> subst b <;> subst p <;> subst q <;> decide

def total (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (w,v)::ys => w*v + total ys

def weight (xs : List (Int × Int)) : Int :=
  match xs with
  | [] => 0
  | (w,_)::ys => w + weight ys

theorem averageBound (xs : List (Int × Int))
    (ok : ∀ x ∈ xs, 0 ≤ x.1 ∧ -2 ≤ x.2 ∧ x.2 ≤ 2) :
    -2 * weight xs ≤ total xs ∧ total xs ≤ 2 * weight xs := by
  induction xs with
  | nil => simp [total,weight]
  | cons x xs ih =>
    rcases x with ⟨w,v⟩
    have h : 0 ≤ w ∧ -2 ≤ v ∧ v ≤ 2 := ok (w,v) (by simp)
    have t:=ih (by intro z hz; exact ok z (by simp [hz]))
    have lo:=Int.mul_le_mul_of_nonneg_left h.2.1 h.1
    have hi:=Int.mul_le_mul_of_nonneg_left h.2.2 h.1
    simp only [weight,total,Int.mul_add]
    omega
#print axioms localBound
#print axioms averageBound
end Correlations

namespace Radial
-- x,y are increments each evaluated on the unperturbed background.
-- d = outer radius minus twice the background mass, cleared in the identity.
def numerator (d x y : Int) := d*x + (d-2*x)*y
theorem interaction (d x y : Int) :
    numerator d x y=d*(x+y)-2*(x*y) := by
  simp only [numerator,Int.sub_mul,Int.mul_add,Int.mul_assoc]
  omega
theorem strictLoss (d x y : Int) (a : 0<x) (b : 0<y) :
    numerator d x y<d*(x+y) := by
  have pos:=Int.mul_pos a b
  rw [interaction]
  omega
theorem radiusChange (d e x y : Int) (a : 0<x) (b : 0<y) (lt : d<e) :
    e*numerator d x y < d*numerator e x y := by
  have h:=Int.mul_lt_mul_of_pos_right lt (Int.mul_pos (show 0<(2:Int) by decide) (Int.mul_pos a b))
  rw [interaction,interaction,Int.mul_sub,Int.mul_sub,Int.mul_left_comm e d]
  omega
#print axioms interaction
#print axioms strictLoss
#print axioms radiusChange
end Radial
