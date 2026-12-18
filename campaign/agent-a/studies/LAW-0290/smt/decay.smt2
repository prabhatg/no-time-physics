; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (= (+ y x) 2.0))
(assert
 (let ((?x84 (* y y)))
 (= ?x84 (+ (* x x) 2.0))))
(assert
 (and (distinct (* x 2.0) 1.0) true))
(check-sat)
