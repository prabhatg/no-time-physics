; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (= (+ a c) (+ b d)))
(assert
 (and (distinct (- a b) (- d c)) true))
(check-sat)
