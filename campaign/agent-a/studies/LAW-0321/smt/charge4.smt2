; benchmark generated from python API
(set-info :status unknown)
(declare-fun z0 () Int)
(declare-fun z1 () Int)
(declare-fun z2 () Int)
(assert
 (or (= z0 0) (= z0 1)))
(assert
 (or (= (- z1 z0) (- 1)) (= (- z1 z0) 0)))
(assert
 (or (= (- z2 z1) 0) (= (- z2 z1) 1)))
(assert
 (or (= (- z2) (- 1)) (= (- z2) 0)))
(assert
 (and (distinct (+ z0 (- z1 z0) (- z2 z1) (- z2)) 0) true))
(check-sat)
