; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 0.0))
(assert
 (and (distinct (+ 1.0 (* (- x 1.0) (- (* 2.0 x) 3.0))) 4.0) true))
(check-sat)
