; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 8.0))
(assert
 (let ((?x97 (* x y)))
 (>= (/ 7081.0 50000.0) ?x97)))
(assert
 (< (/ 9.0 500.0) x))
(check-sat)
