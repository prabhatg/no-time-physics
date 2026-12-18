; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(assert
 (> d 0.0))
(assert
 (< (+ (* (* 2.0 d) d) (* 3.0 d)) 1.0))
(assert
 (or (<= (- 1.0 d) 0.0) (<= (- (/ d 3.0) (* d d)) 0.0)))
(check-sat)
