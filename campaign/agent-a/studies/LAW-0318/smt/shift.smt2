; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun k () Real)
(assert
 (and (distinct x y) true))
(assert
 (let ((?x170 (* k y)))
 (let ((?x184 (* x k)))
 (= ?x184 ?x170))))
(assert
 (and (distinct k 0.0) true))
(check-sat)
