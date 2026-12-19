; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (and (distinct a b) true))
(assert
 (and (distinct c 0.0) true))
(assert
 (and (distinct d 0.0) true))
(assert
 (= (+ (* (- a b) c) d) 0.0))
(check-sat)
