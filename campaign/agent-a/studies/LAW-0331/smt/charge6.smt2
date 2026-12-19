; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (= x 6.0))
(assert
 (> (* x (^ (+ x 1.0) 3.0)) (* 64.0 (+ (* 3.0 x) 4.0))))
(check-sat)
