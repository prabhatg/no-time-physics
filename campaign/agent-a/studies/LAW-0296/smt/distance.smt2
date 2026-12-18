; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun x () Real)
(assert
 (= h 2.0))
(assert
 (= x 3.0))
(assert
 (let ((?x57 (* h x)))
(= ?x57 (* (/ h 2.0) (* 2.0 x)))))
(check-sat)
