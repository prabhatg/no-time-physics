; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun d () Real)
(assert
 (> x 0.0))
(assert
 (> d 1.0))
(assert
 (> x (* (* 4.0 d) d)))
(assert
 (< (- (+ 1.0 x) (/ (* x x) (* d d))) 0.0))
(check-sat)
