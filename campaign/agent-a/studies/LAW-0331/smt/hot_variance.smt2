; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= v 1.0))
(assert
 (= w 2.0))
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (let ((?x65 (* y w)))
(let ((?x92 (* x v)))
(and (distinct ?x92 ?x65) true))))
(check-sat)
