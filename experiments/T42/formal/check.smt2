(set-logic QF_LIA)(declare-const e Int)(declare-const ks Int)(declare-const kr Int)
(assert (not (and (= (+ ks (- e ks)) e) (= (+ ks kr (- e ks kr)) e))))
(check-sat-using (then (using-params simplify :som true) smt))
