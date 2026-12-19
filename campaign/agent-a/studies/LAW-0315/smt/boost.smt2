; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun y () Real)
(declare-fun q () Real)
(assert
 (> b 0.0))
(assert
 (let ((?x80 (* b x)))
 (= p ?x80)))
(assert
 (let ((?x110 (* b q)))
 (= ?x110 y)))
(assert
 (let ((?x30 (* x y)))
(let ((?x66 (* p q)))
(and (distinct ?x66 ?x30) true))))
(check-sat)
