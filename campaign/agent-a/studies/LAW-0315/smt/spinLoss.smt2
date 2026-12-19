; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (> (/ 1.0 2.0) a))
(assert
 (>= (/ (- (- 1.0 a)) 2.0) (- (/ 1.0 4.0))))
(check-sat)
