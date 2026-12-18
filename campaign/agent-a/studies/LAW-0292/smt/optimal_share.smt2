; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (= y (* x (- 1.0 x))))
(assert
 (> (* (* 12.0 y) (- 1.0 (* 3.0 y))) 1.0))
(check-sat)
