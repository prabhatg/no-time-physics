; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (>= m 0.0))
(assert
 (= (* (* (+ 1.0 m) a) a) 6.0))
(assert
 (let ((?x186 (+ (- (* x x) (* (* (* 2.0 a) x) y)) (* (* 6.0 y) y))))
(< ?x186 0.0)))
(check-sat)
