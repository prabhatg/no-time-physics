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
 (let ((?x111 (* b x)))
 (= p ?x111)))
(assert
 (let ((?x228 (* b q)))
 (= ?x228 y)))
(assert
 (let ((?x748 (* x y)))
(let ((?x324 (* p q)))
(and (distinct ?x324 ?x748) true))))
(check-sat)
