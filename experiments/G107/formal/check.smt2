(set-logic QF_LIA)(declare-const p Int)(declare-const t Int)(declare-const L Int)(declare-const q Int)
(assert (and (<= p t) (<= q (+ p 1)) (< (+ t 1) L) (= q L)))
(check-sat-using (then (using-params simplify :som true) smt))
