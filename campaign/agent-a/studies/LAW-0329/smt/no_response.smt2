; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun g () Real)
(assert
 (= c 1.0))
(assert
 (= g 0.0))
(assert
 (= (* (* c g) g) 0.0))
(check-sat)
