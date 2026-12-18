; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (< x 8.0))
(assert
 (> y 0.0))
(assert
 (let ((?x103 (* y y)))
 (= ?x103 (+ 1.0 x))))
(assert
 (>= y 3.0))
(check-sat)
