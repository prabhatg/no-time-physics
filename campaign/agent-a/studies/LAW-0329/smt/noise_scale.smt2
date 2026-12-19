; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (> c 0.0))
(assert
 (> g 0.0))
(assert
 (> h 0.0))
(assert
 (= (* (* c g) g) (* (* c h) h)))
(assert
 (and (distinct h g) true))
(check-sat)
