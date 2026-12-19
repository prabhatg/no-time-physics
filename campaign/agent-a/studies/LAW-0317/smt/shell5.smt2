; benchmark generated from python API
(set-info :status unknown)
(declare-fun z4 () Int)
(declare-fun z3 () Int)
(declare-fun z2 () Int)
(declare-fun z1 () Int)
(declare-fun z0 () Int)
(assert
 (let ((?x58 (* z4 z4)))
 (let ((?x380 (* z3 z3)))
 (let ((?x2125 (* z2 z2)))
 (let ((?x746 (* z1 z1)))
 (let ((?x722 (* z0 z0)))
 (= (+ ?x722 ?x746 ?x2125 ?x380 ?x58) 1)))))))
(assert
 (let ((?x978 (+ (ite (and (distinct z0 0) true) 1 0) (ite (and (distinct z1 0) true) 1 0) (ite (and (distinct z2 0) true) 1 0) (ite (and (distinct z3 0) true) 1 0) (ite (and (distinct z4 0) true) 1 0))))
(let (($x481 (and (= ?x978 1) (<= (ite (> z0 0) z0 (- z0)) 1) (<= (ite (> z1 0) z1 (- z1)) 1) (<= (ite (> z2 0) z2 (- z2)) 1) (<= (ite (> z3 0) z3 (- z3)) 1) (<= (ite (> z4 0) z4 (- z4)) 1))))
(not $x481))))
(check-sat)
