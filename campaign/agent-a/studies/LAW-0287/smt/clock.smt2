; benchmark generated from python API
(set-info :status unknown)
(declare-fun time () Real)
(declare-fun h () Real)
(declare-fun J () Real)
(assert
 (> time 0.0))
(assert
 (> h 0.0))
(assert
 (> J 0.0))
(assert
 (or (and (distinct (* (/ time 2.0) (* 2.0 h)) (* time h)) true) (and (distinct (* (/ time 2.0) (* 2.0 J)) (* time J)) true)))
(check-sat)
