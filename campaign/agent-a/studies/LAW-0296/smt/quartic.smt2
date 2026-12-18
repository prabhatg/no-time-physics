; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a b) (+ a (/ b 4.0))))
(assert
 (and (distinct b 0.0) true))
(check-sat)
