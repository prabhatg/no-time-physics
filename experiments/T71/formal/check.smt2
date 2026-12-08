(declare-const a Real) (declare-const b Real) (assert (and (= (+ a b) 0) (not (= (* (+ a b) (+ a b)) 0))))
(check-sat)
