; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 100.0))
(assert
 (< (* 100.0 (+ 1.0 (* 3.0 x))) (* 92.0 (+ (+ 1.0 (* 3.0 x)) (/ x 4.0)))))
(check-sat)
