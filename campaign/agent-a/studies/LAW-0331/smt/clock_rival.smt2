; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= p 2.0))
(assert
 (= q 1.0))
(assert
 (let ((?x96 (* y q)))
(let ((?x60 (* x p)))
(= ?x60 ?x96))))
(check-sat)
