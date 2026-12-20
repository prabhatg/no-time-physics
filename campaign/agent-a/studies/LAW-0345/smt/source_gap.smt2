; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x51 (* 10000.0 y)))
 (> ?x51 x)))
(assert
 (let ((?x141 (* 10000000000000000.0 z)))
 (< ?x141 x)))
(assert
 (let ((?x111 (* 99.0 y)))
(>= (* 100.0 z) ?x111)))
(check-sat)
