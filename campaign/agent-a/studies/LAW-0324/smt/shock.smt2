; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (= (* 5.0 b) 1.0))
(assert
 (<= (* a b) 0.0))
(check-sat)
