; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= a (* 6.0 b)))
(assert
 (<= a 0.0))
(check-sat)
