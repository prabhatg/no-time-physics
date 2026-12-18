; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (>= x 0.0))
(assert
 (<= (* (* 999889.0 x) x) (* 28.0 x)))
(assert
 (let ((?x37 (* x x)))
(<= (/ 1.0 1000000000.0) ?x37)))
(check-sat)
