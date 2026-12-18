; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun a () Int)
(assert
 (= (+ (* a 5) (* b 3)) 1))
(check-sat)
