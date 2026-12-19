; benchmark generated from python API
(set-info :status unknown)
(declare-fun z0 () Int)
(declare-fun z1 () Int)
(declare-fun z2 () Int)
(declare-fun z3 () Int)
(declare-fun z4 () Int)
(declare-fun z5 () Int)
(declare-fun z6 () Int)
(declare-fun z7 () Int)
(declare-fun z8 () Int)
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
 (or (= (- z5 z4) (- 1)) (= (- z5 z4) 0)))
(assert
 (or (= (- z6 z5) 0) (= (- z6 z5) 1)))
(assert
 (or (= (- z7 z6) (- 1)) (= (- z7 z6) 0)))
(assert
 (or (= (- z8 z7) 0) (= (- z8 z7) 1)))
(assert
 (or (= (- z8) (- 1)) (= (- z8) 0)))
(assert
 (let ((?x240 (- z8)))
(let ((?x153 (- z8 z7)))
(let ((?x250 (- z7 z6)))
(let ((?x132 (- z6 z5)))
(let ((?x128 (- z5 z4)))
(let ((?x38 (- z4 z3)))
(let ((?x99 (- z3 z2)))
(let ((?x52 (- z2 z1)))
(let ((?x25 (- z1 z0)))
(and (distinct (+ z0 ?x25 ?x52 ?x99 ?x38 ?x128 ?x132 ?x250 ?x153 ?x240) 0) true)))))))))))
(check-sat)
