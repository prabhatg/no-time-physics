; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun p () Real)
(assert
 (> d 0.0))
(assert
 (= (* p (+ 3.0 (* 4.0 d))) 3.0))
(assert
 (>= (* (* 4.0 d) p) 3.0))
(check-sat)
