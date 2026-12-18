; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun m () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x108 (* 2.0 x)))
 (= t ?x108)))
(assert
 (= (* m 2.0) y))
(assert
 (let ((?x104 (* x y)))
(= (* t m) ?x104)))
(check-sat)
