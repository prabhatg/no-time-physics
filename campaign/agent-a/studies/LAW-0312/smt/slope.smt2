; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (= (+ b d) 1.0))
(assert
 (>= b 0.0))
(assert
 (<= (/ 19.0 20.0) d))
(assert
 (< (/ 1.0 20.0) b))
(check-sat)
