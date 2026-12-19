; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= p 4.0))
(assert
 (= q 1.0))
(assert
 (= r 8.0))
(assert
 (= (* s 2.0) 1.0))
(assert
 (let ((?x827 (* r s)))
 (let ((?x9981 (* p q)))
 (= ?x9981 ?x827))))
(assert
 (and (distinct p r) true))
(check-sat)
