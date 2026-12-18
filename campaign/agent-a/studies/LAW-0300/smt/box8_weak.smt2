; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (>= x 1417431.0))
(assert
 (<= x 103733700.0))
(assert
 (>= y 2690403119.0))
(assert
 (<= y 2860619614.0))
(assert
 (<= (+ x z) (- 12020937610.0)))
(assert
 (>= (+ y z) (- 9331955577.0)))
(assert
 (let (($x112 (<= x 0.0)))
(or $x112 (>= x y))))
(check-sat)
