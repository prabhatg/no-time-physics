; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(assert
 (= m 1.0))
(assert
 (= a 1.0))
(assert
 (let ((?x329 (* 4.0 m)))
 (let ((?x666 (* 5.0 a)))
 (> ?x666 ?x329))))
(assert
 (let ((?x329 (* 4.0 m)))
(< a ?x329)))
(check-sat)
