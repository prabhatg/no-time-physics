; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (= (* y (+ 1.0 (* 3.0 x))) x))
(assert
 (<= (/ 1.0 3.0) y))
(check-sat)
