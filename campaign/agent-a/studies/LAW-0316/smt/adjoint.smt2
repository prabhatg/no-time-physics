; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (/ 3.0 2.0) x))
(assert
 (> (/ (* 9.0 x) 4.0) 3.0))
(assert
 (> (+ x 2.0) 3.0))
(check-sat)
