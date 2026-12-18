; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (>= x 5325166.0))
(assert
 (<= x 55353568088.0))
(assert
 (>= y 17692265928.0))
(assert
 (<= y 99472009956.0))
(assert
 (<= (+ x z) (- 192343269013.0)))
(assert
 (>= (+ y z) (- 174656687427.0)))
(assert
 (let (($x112 (<= x 0.0)))
(or $x112 (>= x y))))
(check-sat)
