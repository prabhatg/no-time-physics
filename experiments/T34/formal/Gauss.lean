import Std.Tactic

namespace T34

def GL (b n l : Int) : Int := n - b - (l - 1)
def GR (b n r : Int) : Int := b - n - r

theorem matchedHop (b n l r : Int) :
    GL b (n-1) (l-1) = GL b n l ∧ GR b (n-1) (r+1) = GR b n r := by
  unfold GL GR
  omega

theorem undressedHop (b n l r : Int) :
    GL b n (l-1) = GL b n l + 1 ∧ GR b n (r+1) = GR b n r - 1 := by
  unfold GL GR
  omega
end T34
