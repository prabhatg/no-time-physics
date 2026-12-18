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
 (let ((?x69 (* 2.0 y)))
 (= t ?x69)))
(assert
 (= (* m 2.0) x))
(assert
 (let ((?x32 (* x y)))
(= (* t m) ?x32)))
(check-sat)
