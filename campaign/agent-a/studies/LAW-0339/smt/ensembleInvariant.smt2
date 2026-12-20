; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct (+ (/ (+ 1.0 x) 2.0) (/ (- 1.0 x) 2.0)) 1.0) true))
(check-sat)
