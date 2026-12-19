; benchmark generated from python API
(set-info :status unknown)
(declare-fun z1 () Int)
(declare-fun z0 () Int)
(assert
 (= (+ (* z0 z0) (* z1 z1)) 1))
(assert
 (let ((?x1879 (+ (ite (and (distinct z0 0) true) 1 0) (ite (and (distinct z1 0) true) 1 0))))
(let (($x94 (and (= ?x1879 1) (<= (ite (> z0 0) z0 (- z0)) 1) (<= (ite (> z1 0) z1 (- z1)) 1))))
(not $x94))))
(check-sat)
