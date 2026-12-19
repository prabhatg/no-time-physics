; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x48 (+ (+ (* 4.0 (^ x 4.0)) (* 9.0 (^ x 3.0))) (* 3.0 (^ x 2.0)))))
(<= ?x48 (+ (* 2.0 (^ x 3.0)) (* 2.0 (^ x 2.0))))))
(check-sat)
