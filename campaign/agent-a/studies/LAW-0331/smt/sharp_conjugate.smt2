; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x123 (/ a 2.0)))
 (= x ?x123)))
(assert
 (let ((?x123 (/ a 2.0)))
 (= y ?x123)))
(assert
 (let ((?x34 (* y y)))
(let ((?x47 (* x x)))
(and (distinct ?x47 ?x34) true))))
(check-sat)
