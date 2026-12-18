; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= b 0.0))
(assert
 (and (distinct a 0.0) true))
(assert
 (= (+ a b) (+ a (/ b 4.0))))
(check-sat)
