; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun a () Real)
(declare-fun k () Real)
(assert
 (> m 0.0))
(assert
 (let ((?x329 (* 4.0 m)))
 (< a ?x329)))
(assert
 (and (distinct k 0.0) true))
(assert
 (let ((?x702 (* a k)))
(= ?x702 (* (* 4.0 m) k))))
(check-sat)
