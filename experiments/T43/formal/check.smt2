(set-logic QF_LIA)(declare-const n Int)(declare-const a Int)
(assert (not (= (mod (- (+ n a) a) 32) (mod n 32))))
(check-sat-using (then (using-params simplify :som true) smt))
