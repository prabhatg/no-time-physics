import Std
namespace Exchange

def safe (r : Int) := 0 ≤ r ∧ r ≤ 7
def digit (d : Int) := 4 ≤ d ∧ d ≤ 6
def high (r d : Int) : Int := if r+d ≥ 8 then 1 else 0
def move (r d : Int) : Int := r+d-8*high r d
def back (s d : Int) : Int := if s < d then s+8-d else s-d

theorem bounded {r d : Int} (a : safe r) (b : digit d) : safe (move r d) := by
  unfold safe digit at *
  unfold move high
  split <;> omega

theorem inverse {r d : Int} (a : safe r) :
    back (move r d) d = r := by
  unfold safe at a
  unfold move high back
  split <;> split <;> omega

theorem onto {s d : Int} (a : safe s) (b : digit d) :
    safe (back s d) ∧ move (back s d) d = s := by
  unfold safe digit at *
  unfold move high back
  split <;> split <;> omega

theorem recover {r d : Int} (a : safe r) :
    high r d = if move r d < d then 1 else 0 := by
  unfold safe at a
  unfold move high
  split <;> split <;> omega

theorem twoStocks (r s : Int) :
    3*r+3*(7-r) = 3*s+3*(7-s) ∧ (7-r)-(7-s) = s-r := by omega

theorem donor {r d : Int} (a : safe r) (b : digit d) :
    let s := move r d
    (high r d = 0 ∧ 4 ≤ s-r ∧ s-r ≤ 7-r) ∨
    (high r d = 1 ∧ 2 ≤ r-s ∧ r-s ≤ r) := by
  unfold safe digit at *
  simp only [move, high]
  split <;> omega

theorem raceMargin {r d : Int} (a : safe r) (b : digit d) :
    let s := move r d
    192*(s-r) ≥ 129+48*high r d+207 ∨ 192*(r-s) ≥ 129+48*high r d+207 := by
  have h := donor a b
  dsimp at *
  omega

theorem capacity {r s t c m : Int} (a : 0 ≤ r) (b : t ≤ c)
    (tight : c < 2*m) (h : s-r ≥ m) : t-s < m := by omega

theorem predict {r d e : Int} (a : safe r) (b : digit d) (c : digit e)
    (obs : high r d = 0) : high (move r d) e = 1 := by
  unfold safe digit at *
  unfold move
  rw [obs]
  unfold high
  split <;> omega

theorem triple {r a b c d : Int} (hr : safe r) (ha : digit a) (hb : digit b)
    (hc : digit c) (hd : digit d) (i : high r a = 1)
    (j : high (move r a) b = 1) (k : high (move (move r a) b) c = 1) :
    high (move (move (move r a) b) c) d = 0 := by
  unfold safe at hr
  unfold digit at ha hb hc hd
  unfold move at *
  rw [k,j,i]
  unfold high
  split <;> omega

theorem ambiguity {r : Int} (a : 2 ≤ r) (b : r ≤ 3) :
    high r 4 = 0 ∧ high r 6 = 1 := by
  unfold high
  split <;> split <;> omega

theorem preLow {r d : Int} (a : safe r) (b : digit d) (h : high r d = 0) :
    0 ≤ r ∧ r ≤ 3 := by
  unfold safe digit at *
  unfold high at h
  split at h <;> omega

theorem fork {r : Int} (a : 0 ≤ r) (b : r ≤ 3) :
    ∃ d : Int, digit d ∧ high r d = 0 ∧
    (2 ≤ move (move r d) 4 ∧ move (move r d) 4 ≤ 3) ∧
    (2 ≤ move (move (move r d) 6) 6 ∧ move (move (move r d) 6) 6 ≤ 3) := by
  have cases : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3 := by omega
  rcases cases with h|h|h|h <;> subst r
  · exact ⟨6, by unfold digit; decide⟩
  · exact ⟨6, by unfold digit; decide⟩
  · exact ⟨4, by unfold digit; decide⟩
  · exact ⟨4, by unfold digit; decide⟩

theorem swapBreaks : high 0 6 = 0 ∧ high (7-move 0 6) 5 = 0 := by decide
theorem relaxationBreaks : high 0 3 = 0 ∧ high (move 0 3) 4 = 0 := by decide
theorem gapBreaks : high 0 5 = 0 ∧ high (move (move 0 5) 5) 5 = 0 := by decide

def finish : Int → List Int → Int
  | r, [] => r
  | r, d::ds => finish (move r d) ds
def hits : Int → List Int → Int
  | _, [] => 0
  | r, d::ds => high r d + hits (move r d) ds

theorem balance (r : Int) (ds : List Int) :
    finish r ds + 8 * hits r ds = r + ds.sum := by
  induction ds generalizing r with
  | nil => simp [finish,hits]
  | cons d ds ih =>
    have k := ih (move r d)
    simp only [finish,hits,List.sum_cons]
    have j : move r d = r+d-8*high r d := rfl
    omega

theorem confined {r : Int} (ds : List Int) (a : safe r) (b : ∀ d ∈ ds, digit d) :
    safe (finish r ds) := by
  induction ds generalizing r with
  | nil => exact a
  | cons d ds ih =>
    exact ih (bounded a (b d (by simp))) (fun e he => b e (by simp [he]))

theorem count {r : Int} (ds : List Int) (a : safe r) (b : ∀ d ∈ ds, digit d) :
    hits r ds = (r + ds.sum) / 8 := by
  have h := balance r ds
  have k := confined ds a b
  unfold safe at k
  omega

theorem phase (r : Int) (ds : List Int) :
    (finish r ds - r) % 8 = ds.sum % 8 := by
  have h := balance r ds
  omega

theorem error {r : Int} (ds : List Int) (a : safe r) (b : ∀ d ∈ ds, digit d) :
    -7 ≤ 8*hits r ds - ds.sum ∧ 8*hits r ds - ds.sum ≤ 7 := by
  have h := balance r ds
  have k := confined ds a b
  unfold safe at a k
  omega

#print axioms bounded
#print axioms inverse
#print axioms onto
#print axioms recover
#print axioms twoStocks
#print axioms donor
#print axioms raceMargin
#print axioms capacity
#print axioms predict
#print axioms triple
#print axioms ambiguity
#print axioms preLow
#print axioms fork
#print axioms swapBreaks
#print axioms relaxationBreaks
#print axioms gapBreaks
#print axioms balance
#print axioms confined
#print axioms count
#print axioms phase
#print axioms error
end Exchange
