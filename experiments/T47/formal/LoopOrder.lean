import Std.Tactic

structure Q where
  w : Int
  x : Int
  y : Int
  z : Int
deriving DecidableEq

def mul (a b : Q) : Q :=
  ⟨a.w*b.w-a.x*b.x-a.y*b.y-a.z*b.z, a.w*b.x+b.w*a.x+a.y*b.z-a.z*b.y,
   a.w*b.y+b.w*a.y+a.z*b.x-a.x*b.z, a.w*b.z+b.w*a.z+a.x*b.y-a.y*b.x⟩

def A : Q := ⟨1,1,0,0⟩
def B : Q := ⟨1,0,1,0⟩
def C : Q := ⟨1,0,0,1⟩

-- Common per-link sqrt(2) normalization omitted on both three-link products.
theorem ordering : (mul C (mul B A)).w = 2 ∧ (mul B (mul C A)).w = 0 := by decide
