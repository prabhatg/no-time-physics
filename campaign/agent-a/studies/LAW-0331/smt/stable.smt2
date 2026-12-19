; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun t () Real)
(declare-fun e () Real)
(declare-fun k () Real)
(assert
 (= m 1.0))
(assert
 (= t 1.0))
(assert
 (> e 0.0))
(assert
 (let ((?x135 (* e e)))
 (= ?x135 (+ (* m m) (* t t)))))
(assert
 (let ((?x83 (^ m 4.0)))
 (let ((?x91 (* k (^ e 3.0))))
 (= ?x91 ?x83))))
(assert
 (> k 0.0))
(check-sat)
