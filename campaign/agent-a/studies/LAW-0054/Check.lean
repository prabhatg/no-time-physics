import Std
namespace Carrier
inductive Step where | F | R | L | D
def delta : Step → Int × Int × Int × Int
  | .F => (1,2,0,0)
  | .R => (-1,-2,0,0)
  | .L => (0,-3,1,0)
  | .D => (0,-3,0,1)
def record : List Step → Int × Int × Int × Int
  | [] => (0,0,0,0)
  | a :: as =>
    let (w,x,b,d) := record as
    let (u,y,c,e) := delta a
    (w+u,x+y,b+c,d+e)
theorem conservation (path : List Step) :
    let (w,x,b,d) := record path
    2*w-x=3*(b+d) := by
  induction path with
  | nil => decide
  | cons s ss ih =>
    cases h : record ss with
    | mk w rest =>
      rcases rest with ⟨x,b,d⟩
      rw [h] at ih
      dsimp at ih
      cases s <;> simp [record,delta,h] <;> omega
theorem join (w v x y a b : Int)
    (p : 2*w-x=3*a) (q : 2*v-y=3*b) :
    2*(w+v)-(x+y)=3*(a+b) := by omega

-- Excess length beyond one per product is the number of dark runs.
def dark : List Bool → Int
  | [] => 0
  | s :: ss => dark ss + if s then 1 else 0
def pairs (prev : Bool) : List Bool → Int
  | [] => 0
  | s :: ss => pairs s ss + if prev && s then 1 else 0
def runs (prev : Bool) : List Bool → Int
  | [] => 0
  | s :: ss => runs s ss + if !prev && s then 1 else 0
theorem cluster (p : Bool) (l : List Bool) :
    dark l - pairs p l = runs p l := by
  induction l generalizing p with
  | nil => rfl
  | cons s ss ih =>
    specialize ih s
    cases p <;> cases s <;> simp [dark,pairs,runs] at * <;> omega

theorem necessaryBounds (p b d r : Int)
    (total : p=b+d) (supply : r≤d) (separation : r≤b+1) :
    r-1 ≤ b ∧ b ≤ p-r := by omega
end Carrier
