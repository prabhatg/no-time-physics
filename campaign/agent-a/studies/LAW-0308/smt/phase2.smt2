; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun x () Real)
(assert
 (= u 0.0))
(assert
 (= (+ (- x 1.0) u) 0.0))
(assert
 (and (distinct x 1.0) true))
(check-sat)
