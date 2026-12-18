; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (<= r 1.0))
(assert
 (<= s 1.0))
(assert
 (>= (/ (+ (+ 1.0 (* 2.0 r)) s) 6.0) (^ (/ 19.0 20.0) 3.0)))
(check-sat)
