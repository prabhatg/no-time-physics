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
 (let (($x40 (and (<= (* 3.0 x) 2.0) (> (- (* (* 3.0 y) y) (* (* 2.0 x) x)) 0.0))))
(or (> (- (* (* 3.0 y) y) (* (* 2.0 x) x)) 1.0) $x40)))
(check-sat)
