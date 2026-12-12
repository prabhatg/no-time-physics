import Lean

namespace Law0069

theorem reversing_edge (forward reverse : Int) :
    4 * (forward + reverse) = 4 * (reverse + forward) ∧
    reverse - forward = -(forward - reverse) := by
  omega

theorem balanced_corner (incoming outgoing support : Int)
    (exchange : support = incoming - outgoing) :
    outgoing + support = incoming := by
  omega

def flux (a b : Int) := a - b

theorem link_cancel (a b : Int) : flux a b + flux b a = 0 := by
  unfold flux
  omega

def curl (bottom right top left : Int) := bottom + right - top - left

theorem curl_gauge_invariant (bottom right top left a b c d : Int) :
    curl (bottom + b - a) (right + c - b) (top + c - d) (left + d - a)
      = curl bottom right top left := by
  unfold curl
  omega

theorem adjacent_plaquettes (bottom inner top left₁ left₂ right₁ right₂ : Int) :
    curl bottom right₁ inner left₁ + curl inner right₂ top left₂
      = curl bottom (right₁ + right₂) top (left₁ + left₂) := by
  unfold curl
  omega

theorem strip_telescope (x₁ x₂ y₁ y₂ y₃ : Int) :
    (x₁ + y₂ - y₁) + (x₂ + y₃ - y₂) = x₁ + x₂ + y₃ - y₁ := by
  omega

theorem mixed_component_unchanged (current : Int) :
    (-4) * current - 0 = (-4) * current := by
  omega

theorem angle_reversal (even odd : Int) :
    even + (-odd) = even - odd ∧ even - (-odd) = even + odd := by
  omega

theorem common_reference_cancels (even odd shift : Int) :
    (even + odd + shift) - (even - odd + shift) = 2 * odd := by
  omega

theorem energy_only_cannot_match (even odd call : Int) (nonzero : odd ≠ 0) :
    ¬ (call = even + odd ∧ call = even - odd) := by
  omega

theorem matched_bypass (even odd : Int) (nonzero : odd ≠ 0) :
    even + odd ≠ even - odd ∧ even + (-odd) = even - odd := by
  omega

end Law0069
