; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (and (distinct t 0.0) true))
(assert
 (= (* t a) (* t b)))
(assert
 (and (distinct a b) true))
(check-sat)
