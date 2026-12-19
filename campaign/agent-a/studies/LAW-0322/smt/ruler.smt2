; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (= p 1.0))
(assert
 (= q 2.0))
(assert
 (let ((?x1389 (* x y)))
 (= ?x1389 (* p q))))
(assert
 (and (distinct y q) true))
(check-sat)
