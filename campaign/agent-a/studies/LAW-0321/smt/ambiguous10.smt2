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
 (let (($x110 (= z0 1)))
 (or (= z0 0) $x110)))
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
 (= z0 1))
(assert
 (= z8 1))
(check-sat)
