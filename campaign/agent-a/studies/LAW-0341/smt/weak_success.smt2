; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (>= (/ 3.0 125.0) x))
(assert
 (>= y 0.0))
(assert
 (>= (/ 11.0 10000.0) y))
(assert
 (let ((?x69 (+ x y)))
(<= (/ 1.0 20.0) ?x69)))
(check-sat)
