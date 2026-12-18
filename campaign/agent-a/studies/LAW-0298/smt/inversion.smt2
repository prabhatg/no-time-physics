; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun a () Int)
(declare-fun r () Int)
(assert
 (= (+ a b) 0))
(assert
 (= (- a b) 4))
(assert
 (>= r 250))
(assert
 (<= r (- 252 a)))
(assert
 (and (distinct r 250) true))
(check-sat)
