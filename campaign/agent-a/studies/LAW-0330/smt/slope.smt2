; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (> b 0.0))
(assert
 (let ((?x56 (* x y)))
 (> ?x56 0.0)))
(assert
 (let ((?x137 (* b y)))
(let ((?x134 (* b x)))
(>= ?x134 ?x137))))
(check-sat)
