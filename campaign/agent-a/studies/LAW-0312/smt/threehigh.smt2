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
 (let (($x45 (and (>= (* 6.0 x) 1.0) (< (- (* (* 43.0 x) x) (* (* 42.0 y) y)) 1.0))))
(or (< (- (* (* 43.0 x) x) (* (* 42.0 y) y)) 0.0) $x45)))
(check-sat)
