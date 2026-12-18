; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* (* 2.0 a) b) (+ a b)))
(assert
 (and (distinct a 1.0) true))
(assert
 (and (distinct b 1.0) true))
(check-sat)
