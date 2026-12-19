; benchmark generated from python API
(set-info :status unknown)
(declare-fun z2 () Int)
(declare-fun z1 () Int)
(declare-fun z0 () Int)
(assert
 (= (+ (* z0 z0) (* z1 z1) (* z2 z2)) 1))
(assert
 (let ((?x1033 (+ (ite (and (distinct z0 0) true) 1 0) (ite (and (distinct z1 0) true) 1 0) (ite (and (distinct z2 0) true) 1 0))))
(let (($x58 (and (= ?x1033 1) (<= (ite (> z0 0) z0 (- z0)) 1) (<= (ite (> z1 0) z1 (- z1)) 1) (<= (ite (> z2 0) z2 (- z2)) 1))))
(not $x58))))
(check-sat)
