; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (> d 0.0))
(assert
 (<= (+ (* x x) (* d d)) 0.0))
(check-sat)
