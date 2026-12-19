; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x (/ 4987.0 5000.0)))
(assert
 (< x (/ 9977.0 10000.0)))
(assert
 (> y (/ 4851.0 5000.0)))
(assert
 (< y (/ 4853.0 5000.0)))
(assert
 (let (($x89 (>= (ite (> (- x y) 0.0) (- x y) (- (- x y))) (/ 1.0 20.0))))
(let (($x66 (>= (ite (> (- y 1.0) 0.0) (- y 1.0) (- (- y 1.0))) (/ 1.0 20.0))))
(let (($x107 (>= (ite (> (- x 1.0) 0.0) (- x 1.0) (- (- x 1.0))) (/ 1.0 20.0))))
(or $x107 $x66 $x89)))))
(check-sat)
