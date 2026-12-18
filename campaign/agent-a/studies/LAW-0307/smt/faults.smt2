; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun d () Real)
(assert
 (<= (* 100.0 x) 3.0))
(assert
 (= (* 175.0 y) 33.0))
(assert
 (<= (* 100.0 d) 3.0))
(assert
 (<= (- y d) x))
(check-sat)
