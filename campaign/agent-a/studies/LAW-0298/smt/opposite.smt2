; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun a () Int)
(assert
 (= (+ a b) 0))
(assert
 (= (- a b) 4))
(assert
 (or (and (distinct a 2) true) (and (distinct b (- 2)) true)))
(check-sat)
