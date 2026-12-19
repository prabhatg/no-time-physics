; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x71 (* b y)))
 (let ((?x29 (* a x)))
 (= ?x29 ?x71))))
(assert
 (let ((?x141 (* b x)))
 (let ((?x162 (* a y)))
 (= ?x162 ?x141))))
(assert
 (or (and (distinct a b) true) (and (distinct x y) true)))
(check-sat)
