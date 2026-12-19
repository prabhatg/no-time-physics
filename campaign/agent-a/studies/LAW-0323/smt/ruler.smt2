; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun w () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> z 0.0))
(assert
 (> w 0.0))
(assert
 (let ((?x51 (* z w)))
 (let ((?x40 (* x y)))
 (= ?x40 ?x51))))
(assert
 (let ((?x57 (* x w)))
 (= ?x57 (* z y))))
(assert
 (or (and (distinct x z) true) (and (distinct y w) true)))
(check-sat)
