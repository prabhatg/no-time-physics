; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun a () Int)
(declare-fun r () Int)
(assert
 (= a b))
(assert
 (= (+ a b) 0))
(assert
 (= r 252))
(assert
 (<= r (- 252 a)))
(check-sat)
