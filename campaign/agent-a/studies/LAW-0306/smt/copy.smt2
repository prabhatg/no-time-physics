; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Int)
(declare-fun r () Int)
(declare-fun l () Int)
(assert
 (> m 0))
(assert
 (= r m))
(assert
 (= l m))
(assert
 (= (+ r l) m))
(check-sat)
