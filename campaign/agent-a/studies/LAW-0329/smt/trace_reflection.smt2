; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct (^ (- (* 3.0 x) (/ 1.0 2.0)) 2.0) (^ (- (* 3.0 (- (/ 1.0 3.0) x)) (/ 1.0 2.0)) 2.0)) true))
(check-sat)
