; benchmark generated from python API
(set-info :status unknown)
(declare-fun z3 () Int)
(declare-fun z2 () Int)
(declare-fun z1 () Int)
(declare-fun z0 () Int)
(assert
 (= (+ (* z0 z0) (* z1 z1) (* z2 z2) (* z3 z3)) 1))
(assert
 (let ((?x2384 (+ (ite (and (distinct z0 0) true) 1 0) (ite (and (distinct z1 0) true) 1 0) (ite (and (distinct z2 0) true) 1 0) (ite (and (distinct z3 0) true) 1 0))))
(let (($x2369 (and (= ?x2384 1) (<= (ite (> z0 0) z0 (- z0)) 1) (<= (ite (> z1 0) z1 (- z1)) 1) (<= (ite (> z2 0) z2 (- z2)) 1) (<= (ite (> z3 0) z3 (- z3)) 1))))
(not $x2369))))
(check-sat)
