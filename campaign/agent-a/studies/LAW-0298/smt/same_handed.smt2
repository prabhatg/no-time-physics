; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(declare-fun b () Int)
(assert
 (= a 4))
(assert
 (= b 4))
(assert
 (and (distinct a b) true))
(check-sat)
