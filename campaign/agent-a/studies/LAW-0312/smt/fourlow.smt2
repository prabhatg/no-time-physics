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
 (let (($x56 (and (<= (* 3.0 x) 2.0) (> (- (* 3.0 (^ x 4.0)) (* 2.0 (^ x 3.0))) 0.0))))
(or (> (- (* 3.0 (^ x 4.0)) (* 2.0 (^ x 3.0))) 1.0) $x56)))
(check-sat)
