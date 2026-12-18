; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (>= (/ 20703.0 2500.0) a))
(assert
 (<= (/ 8577.0 1000.0) b))
(assert
 (> (/ 59.0 200.0) (- b a)))
(check-sat)
