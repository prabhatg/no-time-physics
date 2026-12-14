import Std
namespace Sharp
-- The real 50:50 contact in the interior, with omitted 1/2 for each probe.
-- Index j is source loss. First alternatives from a single occupied ket.
def sign (b : Bool) : Int := if b then 1 else -1
def step (s : Bool) (v : Int × Int × Int) : Int × Int × Int :=
  (v.1, v.2.1 + sign s*v.1, v.2.2 + sign s*v.2.1)
def amp (a b : Bool) := step b (step a (1,0,0))
def wt (a b : Bool) : Int :=
  let v := amp a b
  v.1*v.1 + v.2.1*v.2.1 + v.2.2*v.2.2
def adj (a b : Bool) : Int :=
  let v := amp a b
  v.1*v.2.1 + v.2.1*v.2.2
def far (a b : Bool) : Int :=
  let v := amp a b
  v.1*v.2.2
def total (f : Bool → Bool → Int) := f false false + f false true + f true false + f true true
theorem write : ∀ a b, amp a b = (1, sign a + sign b, sign a*sign b) := by decide
theorem weights : ∀ a b, wt a b = if a=b then 6 else 2 := by decide
theorem norm : total wt = 16 := by decide
theorem single : ∀ a b, 3*adj a b = if a=b then sign a*2*wt a b else 0 := by decide
theorem double : ∀ a b, (if a=b then 6 else -2)*far a b = wt a b := by decide
theorem unconditional : total adj = 0 ∧ total far = 0 := by decide
theorem signed : 4 * total (fun a b => sign a*sign b*far a b) = total wt := by decide
theorem parity_adjacent (n : Nat) : n%2 ≠ (n+1)%2 := by omega
theorem parity_retains (n : Nat) : n%2 = (n+2)%2 := by omega
theorem copy_kills (n : Nat) : n ≠ n+2 := by omega
theorem shell (n g : Nat) (h : g≤n) : n-g+g=n := by omega
theorem paired_shell (x y k l : Int) :
    x+2+(y-2+k+l)=x+y+k+l := by omega
theorem steady_phase (a b t : Int) : (a+t)-(b+t)=a-b := by omega
theorem closure (a b c : Int) : a-b+(b-c)+(c-a)=0 := by omega
theorem bridge (x y r s a b : Int) :
    (x-a)-(y-b)+(a-b+s-2*r) = x-y+s-2*r := by omega
theorem slip (x a t : Int) : (x+t)-(a+t)=x-a := by omega
theorem chopped (a b t : Int) (h : t≠0) : a-b+t ≠ a-b := by omega
theorem phase_scan (j : Int) (l : -1≤j) (h : j≤1) :
    (j-1)%4=0 ↔ j=1 := by omega
theorem unique_loss (a b n m k l : Int) (h : a=n-2) (g : b=m+2-k-l) :
    n=a+2 ∧ m=b-2+k+l := by omega
theorem two_moments : (3: Int)-1=2 ∧ (3: Int)+1=4 ∧ (-2:Int)≠4 := by decide
theorem quarter (x y : Int) : -y * -y + x*x = x*x + y*y := by
  rw [Int.neg_mul_neg, Int.add_comm]
end Sharp
