; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun s () Real)
(declare-fun d () Real)
(assert
 (= d (- s (* 4.0 (+ a b)))))
(assert
 (> d 0.0))
(assert
 (and (distinct (* (* 4.0 b) d) (- (* (- s (* 4.0 a)) d) (* d d))) true))
(check-sat)
