; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= (+ a b) 0.0))
(assert
 (and (distinct (+ (* c a) (* d b)) 0.0) true))
(assert
 (= c d))
(check-sat)
