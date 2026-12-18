; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun p () Real)
(declare-fun c () Real)
(assert
 (= n 101.0))
(assert
 (<= p 1.0))
(assert
 (<= c (- (/ 1.0 100.0))))
(assert
 (>= (+ p (* n c)) 0.0))
(check-sat)
