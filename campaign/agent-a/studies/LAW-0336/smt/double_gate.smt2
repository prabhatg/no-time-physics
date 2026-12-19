; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x (/ 49827.0 50000.0)))
(assert
 (<= x (/ 12457.0 12500.0)))
(assert
 (>= y (/ 9507.0 10000.0)))
(assert
 (<= y (/ 47537.0 50000.0)))
(assert
 (let (($x63 (>= (ite (> (- x y) 0.0) (- x y) (- (- x y))) (/ 1.0 20.0))))
(let (($x59 (>= (ite (> (- y 1.0) 0.0) (- y 1.0) (- (- y 1.0))) (/ 1.0 20.0))))
(let (($x117 (>= (ite (> (- x 1.0) 0.0) (- x 1.0) (- (- x 1.0))) (/ 1.0 20.0))))
(or $x117 $x59 $x63)))))
(check-sat)
