; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun m () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> k 0.0))
(assert
 (> m 0.0))
(assert
 (let ((?x360 (* a b)))
 (= ?x360 (/ (* k m) 2.0))))
(assert
 (let ((?x360 (* a b)))
(= ?x360 (/ (* (* 3.0 k) m) 8.0))))
(check-sat)
