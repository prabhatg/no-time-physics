; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= k 2.0))
(assert
 (= (* (* b k) k) a))
(assert
 (= a 1.0))
(assert
 (and (distinct b a) true))
(check-sat)
