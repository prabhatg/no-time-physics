; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (= z 2.0))
(assert
 (let ((?x105 (* x x)))
 (<= ?x105 z)))
(assert
 (let ((?x105 (* x x)))
(> ?x105 y)))
(check-sat)
