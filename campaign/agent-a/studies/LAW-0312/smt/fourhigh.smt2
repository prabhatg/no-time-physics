; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (<= x 1.0))
(assert
 (let ((?x35 (^ x 3.0)))
 (let ((?x95 (* y y)))
 (<= ?x95 ?x35))))
(assert
 (let (($x70 (and (>= (* 6.0 x) 1.0) (< (- (* 259.0 (^ x 3.0)) (* 258.0 (^ x 4.0))) 1.0))))
(or (< (- (* 259.0 (^ x 3.0)) (* 258.0 (^ x 4.0))) 0.0) $x70)))
(check-sat)
