; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun m () Real)
(declare-fun f () Real)
(assert
 (> x 0.0))
(assert
 (>= m 0.0))
(assert
 (= (* f (+ x m)) x))
(assert
 (let (($x104 (<= f 0.0)))
(or $x104 (> f 1.0))))
(check-sat)
