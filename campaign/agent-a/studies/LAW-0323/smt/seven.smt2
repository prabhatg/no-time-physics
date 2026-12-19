; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x55 (* 3.0 (^ x 3.0))))
(>= (+ (+ 1.0 (* 8.0 x)) (* (* 10.0 x) x)) (+ (+ (+ 1.0 (* 8.0 x)) (* (* 12.0 x) x)) ?x55))))
(check-sat)
