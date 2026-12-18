; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (or (= (/ 11.0 8.0) a) (= (/ 3.0 2.0) a)))
(assert
 (> a 0.0))
(check-sat)
