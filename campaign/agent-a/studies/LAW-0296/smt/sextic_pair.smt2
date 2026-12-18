; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= (* 4.0 x) 1.0))
(assert
 (< (* 16.0 (+ (- 1.0 (* 5.0 x)) (* (* 5.0 x) x))) 1.0))
(check-sat)
