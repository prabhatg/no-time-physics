; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> (/ 697.0 1000.0) a))
(assert
 (< (/ 153.0 250.0) b))
(assert
 (>= a (+ b (/ 1.0 10.0))))
(check-sat)
