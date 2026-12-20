; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun h () Real)
(assert
 (> m 4833500.0))
(assert
 (= h 100000.0))
(assert
 (let ((?x120 (* 2.0 m)))
(<= ?x120 h)))
(check-sat)
