; benchmark generated from python API
(set-info :status unknown)
(declare-fun z0 () Int)
(declare-fun z1 () Int)
(declare-fun z2 () Int)
(declare-fun z3 () Int)
(declare-fun z4 () Int)
(assert
 (or (= z0 0) (= z0 1)))
(assert
 (or (= (- z1 z0) (- 1)) (= (- z1 z0) 0)))
(assert
 (or (= (- z2 z1) 0) (= (- z2 z1) 1)))
(assert
 (or (= (- z3 z2) (- 1)) (= (- z3 z2) 0)))
(assert
 (or (= (- z4 z3) 0) (= (- z4 z3) 1)))
(assert
 (or (= (- z4) (- 1)) (= (- z4) 0)))
(assert
 (let ((?x71 (- z4)))
(let ((?x38 (- z4 z3)))
(let ((?x99 (- z3 z2)))
(let ((?x52 (- z2 z1)))
(let ((?x25 (- z1 z0)))
(and (distinct (+ z0 ?x25 ?x52 ?x99 ?x38 ?x71) 0) true)))))))
(check-sat)
