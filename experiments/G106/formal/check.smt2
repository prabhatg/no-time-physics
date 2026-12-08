(set-logic QF_NRA)(declare-const w Real)(declare-const a Real)(declare-const b Real)(declare-const u Real)(declare-const v Real)
(define-fun z () Real (- 1 w))
(assert (not (= (+ (* w w a u) (* w z a v) (* z w b u) (* z z b v)) (* (+ (* w a) (* z b)) (+ (* w u) (* z v))))))
(check-sat-using (then (using-params simplify :som true) smt))
