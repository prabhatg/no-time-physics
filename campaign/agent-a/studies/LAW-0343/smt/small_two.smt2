; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (<= x 1.0))
(assert
 (>= x 0.0))
(assert
 (= y (+ (- 1.0 x) (/ (* x x) 6.0))))
(assert
 (<= y 0.0))
(check-sat)
