; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (* 6.0 a) 1.0))
(assert
 (= (* 2.0 b) 1.0))
(assert
 (and (distinct (* 3.0 (- b a)) 1.0) true))
(check-sat)
