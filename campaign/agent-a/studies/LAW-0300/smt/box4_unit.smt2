; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (>= x 185474138844.0))
(assert
 (<= x 628817803503.0))
(assert
 (>= y 1858955499081.0))
(assert
 (<= y 2483167980092.0))
(assert
 (<= (+ x z) (- 4627865689645.0)))
(assert
 (>= (+ y z) (- 2955174705122.0)))
(assert
 (let (($x112 (<= x 0.0)))
(or $x112 (>= x y))))
(check-sat)
