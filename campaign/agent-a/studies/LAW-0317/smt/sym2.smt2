; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun l () Int)
(assert
 (>= i 1))
(assert
 (>= l 1))
(assert
 (= (* 2 i) 2))
(assert
 (= (* 3 l) 2))
(check-sat)
