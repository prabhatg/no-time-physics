; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= z 3.0))
(assert
 (let ((?x86 (* 2.0 x)))
 (< ?x86 z)))
(assert
 (let ((?x73 (* 2.0 y)))
(> ?x73 z)))
(check-sat)
