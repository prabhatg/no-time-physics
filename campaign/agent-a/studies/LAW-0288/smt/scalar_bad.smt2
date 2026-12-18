; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= t 12.0))
(assert
 (= a (/ 1.0 2.0)))
(assert
 (= b 1.0))
(assert
 (< (- b (/ (* a t) 3.0)) 0.0))
(check-sat)
