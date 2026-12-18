; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun h () Int)
(assert
 (= l (- 3)))
(assert
 (= h (- 2)))
(assert
 (= (mod (* 2 (+ h l)) 4) 0))
(check-sat)
