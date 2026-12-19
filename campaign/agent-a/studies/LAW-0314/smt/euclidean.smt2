; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun r () Real)
(assert
 (>= b 0.0))
(assert
 (<= b c))
(assert
 (= (* (+ 1.0 b) r) 1.0))
(assert
 (or (< (* (+ 1.0 c) r) 1.0) (> (* (+ 1.0 c) r) (- (+ 1.0 c) b))))
(check-sat)
