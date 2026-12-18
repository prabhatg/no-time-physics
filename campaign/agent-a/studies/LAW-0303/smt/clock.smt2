; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun m () Real)
(declare-fun a () Real)
(assert
 (= x 2.0))
(assert
 (= m 1.0))
(assert
 (= a 16.0))
(assert
 (let ((?x83 (* m (^ x 4.0))))
(= ?x83 a)))
(check-sat)
