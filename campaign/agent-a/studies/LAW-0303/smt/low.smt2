; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun z () Real)
(assert
 (>= a (/ 4573.0 10000.0)))
(assert
 (> b 0.0))
(assert
 (<= b (/ 16.0 5.0)))
(assert
 (= (* z b) a))
(assert
 (< z (/ 1429.0 10000.0)))
(check-sat)
