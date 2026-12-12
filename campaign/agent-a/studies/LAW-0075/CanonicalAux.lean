import Lean

namespace Law0075

theorem antisymmetric_projection (j ji : Int) (opposite : ji = -j) :
    j - ji = 2*j := by omega

theorem local_gate_support (position layers next : Nat)
    (arrived : position ≤ layers) (edge : next ≤ position+1) : next ≤ layers+1 := by omega

-- A small exact unreduced fraction type for this concrete witness.
structure Q where
  num : Int
  den : Int
deriving Inhabited

instance (n : Nat) : OfNat Q n := ⟨⟨Int.ofNat n, 1⟩⟩
instance : Neg Q := ⟨fun a => ⟨-a.num,a.den⟩⟩
instance : Add Q := ⟨fun a b => ⟨a.num*b.den+b.num*a.den,a.den*b.den⟩⟩
instance : Sub Q := ⟨fun a b => a + (-b)⟩
instance : Mul Q := ⟨fun a b => ⟨a.num*b.num,a.den*b.den⟩⟩
instance : Div Q := ⟨fun a b => ⟨a.num*b.den,a.den*b.num⟩⟩

def same (a b : Q) : Bool := a.den != 0 && b.den != 0 && a.num*b.den == b.num*a.den

def link (w : Array Q) (e : Nat) (h : Q) : Array Q :=
  let a := w[e]!
  let b := w[e+1]!
  let x := w[3+e]!
  let mid := (x + h*(b-a)/2)/(1+h*h/2)
  ((w.set! e (a+h*mid)).set! (e+1) (b-h*mid)).set! (3+e) (2*mid-x)

def step (w : Array Q) : Array Q :=
  link (link (link w 0 (1/4)) 1 (1/2)) 0 (1/4)

def generatorMiddle (w : Array Q) : Q := w[4]! - w[3]!

theorem hidden_readout_reappears :
    let y : Array Q := #[1,0,0,0,0]
    let x : Array Q := #[0,0,0,-1/2,0]
    same (generatorMiddle y) 0 = true ∧ same x[1]! 0 = true ∧
      same ((step x)[1]! - generatorMiddle (step y)/2) (-2/297) = true := by decide

theorem equal_hidden_preparation_energy :
    same ((1*1+(-1/2)*(-1/2))/2) (5/8) = true ∧
    same (((-1)*(-1)+(1/2)*(1/2))/2) (5/8) = true := by decide

-- Rows of the unit-weight half-pitch link map, scaled by nine.
theorem scalar_gate_orthogonal :
    (8*8+1*1+4*4 : Int)=81 ∧ (1*1+8*8+(-4)*(-4) : Int)=81 ∧
    ((-4)*(-4)+4*4+7*7 : Int)=81 ∧ (8+8-16 : Int)=0 ∧
    (-32+4+28 : Int)=0 ∧ (-4+32-28 : Int)=0 := by decide

end Law0075
