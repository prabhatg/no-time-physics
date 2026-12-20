; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(assert
 (>= m 10000000000.0))
(assert
 (>= (/ 1.0 2.0) a))
(assert
 (>= x (* (- 1.0 a) m)))
(assert
 (<= v (* 70.0 m)))
(assert
 (let ((?x82 (* x x)))
(let ((?x81 (* 1000000.0 v)))
(>= ?x81 ?x82))))
(check-sat)
