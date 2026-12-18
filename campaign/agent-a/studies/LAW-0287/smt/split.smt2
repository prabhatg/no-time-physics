; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Int)
(declare-fun u () Int)
(assert
 (= (+ u v) 0))
(assert
 (= u 1))
(assert
 (= (mod u 2) 1))
(check-sat)
