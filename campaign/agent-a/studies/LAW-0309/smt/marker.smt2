; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= (+ 25.0 (* 24.0 x)) 49.0))
(assert
 (< x 1.0))
(check-sat)
