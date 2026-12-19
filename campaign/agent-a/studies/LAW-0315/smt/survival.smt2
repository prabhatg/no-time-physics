; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (= (* y (+ 1.0 x)) 1.0))
(assert
 (let (($x41 (<= y 0.0)))
(or $x41 (> y 1.0))))
(check-sat)
