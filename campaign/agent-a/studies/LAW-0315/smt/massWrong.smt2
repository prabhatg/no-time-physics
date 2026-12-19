; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> y x))
(assert
 (>= x 0.0))
(assert
 (<= (+ 1.0 (* 3.0 (^ y 4.0))) (+ 1.0 (* 3.0 (^ x 4.0)))))
(check-sat)
