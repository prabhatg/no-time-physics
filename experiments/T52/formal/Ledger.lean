import Std.Tactic

-- Integer ledger after choosing an exact common energy unit.
theorem two_releases (a b k p q : Int) (h : a + b = k + p + q) :
    a + b - k = p + q := by omega
