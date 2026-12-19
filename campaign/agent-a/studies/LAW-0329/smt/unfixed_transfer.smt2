; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (= c 1.0))
(assert
 (= g 1.0))
(assert
 (= h 2.0))
(assert
 (and (distinct (* (* c g) g) (* (* c h) h)) true))
(check-sat)
