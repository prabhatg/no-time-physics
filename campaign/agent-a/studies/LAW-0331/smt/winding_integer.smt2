; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun w () Real)
(assert
 (= d 1.0))
(assert
 (>= w 1.0))
(assert
 (= d (* (* 2.0 w) w)))
(check-sat)
