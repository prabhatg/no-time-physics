; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Int)
(declare-fun x () Int)
(assert
 (= (+ x y) 15))
(assert
 (= (+ 1 x) 8))
(assert
 (and (distinct y 8) true))
(check-sat)
