; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= t 0.0))
(assert
 (= (* t a) (* t b)))
(assert
 (= a 1.0))
(assert
 (= b 0.0))
(check-sat)
