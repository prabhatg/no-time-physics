; benchmark generated from python API
(set-info :status unknown)
(declare-fun z0 () Int)
(assert
 (= (+ (* z0 z0)) 1))
(assert
 (let (($x590 (and (= (+ (ite (and (distinct z0 0) true) 1 0)) 1) (<= (ite (> z0 0) z0 (- z0)) 1))))
(not $x590)))
(check-sat)
