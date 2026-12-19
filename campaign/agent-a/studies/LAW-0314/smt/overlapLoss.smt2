; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (= (/ 9.0 16.0) (* (* 2.0 x) x)))
(assert
 (>= (/ 1.0 4.0) (- 1.0 x)))
(check-sat)
