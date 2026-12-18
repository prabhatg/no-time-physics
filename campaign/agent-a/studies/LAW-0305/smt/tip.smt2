; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(assert
 (>= m 1.0))
(assert
 (> a 0.0))
(assert
 (let ((?x54 (* a a)))
 (= ?x54 (+ 1.0 (* 2.0 m)))))
(assert
 (= a 1.0))
(check-sat)
