; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 100.0))
(assert
 (> (* 4.0 (+ 1.0 (* 3.0 x))) (* 3.0 (+ 4.0 (* 4.0 x)))))
(check-sat)
