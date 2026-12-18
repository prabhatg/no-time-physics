; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun e () Real)
(assert
 (and (distinct a b) true))
(assert
 (and (distinct c 0.0) true))
(assert
 (= (+ (* c (- a b)) (* (- e e) d)) 0.0))
(check-sat)
