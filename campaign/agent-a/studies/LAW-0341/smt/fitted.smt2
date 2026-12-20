; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (= (/ 4717.0 1000.0) t))
(assert
 (< (/ 27.0 10.0) t))
(assert
 (> (/ 54.0 5.0) t))
(assert
 (> (/ 27.0 10.0) (/ t 10.0)))
(check-sat)
