; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun k () Real)
(declare-fun g () Real)
(declare-fun b () Real)
(declare-fun f () Real)
(declare-fun a () Real)
(assert
 (= (* k t) 1.0))
(assert
 (and (distinct (* (- (* k a) (* k f)) (- (* t b) (* t g))) (* (- a f) (- b g))) true))
(check-sat)
