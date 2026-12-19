; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun t () Real)
(assert
 (= x 5.0))
(assert
 (= y 4.0))
(assert
 (= z 3.0))
(assert
 (= t 2.0))
(assert
 (let ((?x38 (* t (^ y 3.0))))
(let ((?x128 (* x (^ z 3.0))))
(and (distinct ?x128 ?x38) true))))
(check-sat)
