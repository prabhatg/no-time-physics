; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (let ((?x101 (- (^ (+ 1.0 (* 3.0 x)) 2.0) (* x (+ 1.0 (* 3.0 x))))))
(<= (- ?x101 x) 0.0)))
(check-sat)
