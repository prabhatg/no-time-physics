; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun w () Real)
(assert
 (> v 0.0))
(assert
 (>= (* (* 4.0 v) u) 1.0))
(assert
 (let ((?x111 (* 2.0 w)))
 (let ((?x146 (+ ?x111 1.0)))
 (>= ?x146 (+ u v)))))
(assert
 (< (* (* 4.0 v) (- (+ (* 2.0 w) 1.0) v)) 1.0))
(check-sat)
