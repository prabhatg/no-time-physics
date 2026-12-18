; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= a (/ 1.0 2.0)))
(assert
 (= b (/ 1.0 200.0)))
(assert
 (= (/ a 10000.0) (/ b 100.0)))
(assert
 (and (distinct a b) true))
(check-sat)
