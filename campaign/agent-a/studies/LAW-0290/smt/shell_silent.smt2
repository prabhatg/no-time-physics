; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun x () Real)
(assert
 (= (* 2.0 w) 1.0))
(assert
 (= x 0.0))
(assert
 (= (+ (* w w) (* x x)) 0.0))
(check-sat)
