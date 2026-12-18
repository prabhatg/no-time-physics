; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun a () Real)
(assert
 (> q 0.0))
(assert
 (= a (+ (/ q 2.0) (/ q 4.0))))
(assert
 (= a 0.0))
(check-sat)
