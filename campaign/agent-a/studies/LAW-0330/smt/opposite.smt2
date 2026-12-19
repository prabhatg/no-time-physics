; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct x 0.0) true))
(assert
 (and (distinct (+ (^ x 3.0) (^ (- x) 3.0)) 0.0) true))
(check-sat)
