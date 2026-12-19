; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x28 (* x z)))
 (let ((?x53 (* x y)))
 (and (distinct ?x53 ?x28) true))))
(assert
 (= y z))
(check-sat)
