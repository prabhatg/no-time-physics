; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (= (* y (^ (+ 1.0 x) 3.0)) 1.0))
(assert
 (let (($x26 (<= y 0.0)))
(let (($x44 (>= y 1.0)))
(or $x44 $x26))))
(check-sat)
