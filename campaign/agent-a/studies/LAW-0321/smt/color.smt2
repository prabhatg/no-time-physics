; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> t 0.0))
(assert
 (and (distinct (- (- (+ a t) b) (- a b)) t) true))
(check-sat)
