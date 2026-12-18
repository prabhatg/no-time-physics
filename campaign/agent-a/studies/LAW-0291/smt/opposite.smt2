; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (< (+ (^ (+ a b) 2.0) (^ (- a b) 2.0)) (* (* 2.0 a) a)))
(check-sat)
