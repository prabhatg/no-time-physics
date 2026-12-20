; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun v () Real)
(assert
 (= (* 960.0 x) 1.0))
(assert
 (= (* 960.0 y) (- 1.0)))
(assert
 (>= v 0.0))
(assert
 (let ((?x64 (+ (ite (> x 0.0) x (- x)) (ite (> y 0.0) y (- y)))))
 (let ((?x38 (* 4.0 v)))
 (>= ?x38 (^ ?x64 2.0)))))
(assert
 (let ((?x88 (* 921600.0 v)))
(< ?x88 1.0)))
(check-sat)
