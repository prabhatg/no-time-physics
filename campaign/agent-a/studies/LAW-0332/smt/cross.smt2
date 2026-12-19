; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (and (distinct (- (^ (+ a b) 2.0) (^ (- a b) 2.0)) (* (* 4.0 a) b)) true))
(check-sat)
