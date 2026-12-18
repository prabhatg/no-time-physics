; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (= (/ 1.0 20.0) t))
(assert
 (> (- (- 1.0 (* 14.0 t)) (* (* 8.0 t) t)) 0.0))
(check-sat)
