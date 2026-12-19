; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (<= (/ 4.0 3.0) x))
(assert
 (<= x 2.0))
(assert
 (or (> (+ x 2.0) (/ (* 5.0 x) 2.0)) (> (+ x 2.0) 4.0)))
(check-sat)
