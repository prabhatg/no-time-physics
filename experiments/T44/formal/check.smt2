(set-logic QF_LIA)(declare-const n Int)(assert (> n 0))(assert (not (= n (+ 1 (- n 1)))))
(check-sat-using (then (using-params simplify :som true) smt))
