; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (and (distinct a b) true))
(assert
 (and (distinct c d) true))
(assert
 (= (- a c) (- b d)))
(check-sat)
