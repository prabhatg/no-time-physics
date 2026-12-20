; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(assert
 (= x 0.0))
(assert
 (let ((?x111 (* x z)))
 (let ((?x81 (* x y)))
 (= ?x81 ?x111))))
(assert
 (and (distinct y z) true))
(check-sat)
