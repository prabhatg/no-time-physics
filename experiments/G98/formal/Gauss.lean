import Lean

namespace FieldLedger

-- b, bx, by, bxy are the signed, scaled B values on four neighboring faces.
-- The update's contribution to a vertex divergence is exactly zero for integer ledgers.
theorem local_curl_cancels (b bx by_ bxy : Int) :
  (b - by_) - (bx - bxy) - ((b - bx) - (by_ - bxy)) = 0 := by omega
end FieldLedger
#print axioms FieldLedger.local_curl_cancels
