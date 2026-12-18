; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (>= x 46550959939.0))
(assert
 (<= x 47958075083.0))
(assert
 (>= y 144678216792.0))
(assert
 (<= y 146695880793.0))
(assert
 (<= (+ x z) (- 272082525458.0)))
(assert
 (>= (+ y z) (- 173970437392.0)))
(assert
 (let (($x112 (<= x 0.0)))
(or $x112 (>= x y))))
(check-sat)
