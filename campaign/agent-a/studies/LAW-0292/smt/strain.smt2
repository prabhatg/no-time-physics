; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun r () Real)
(assert
 (= r (- (/ 10063.0 7128.0) (* (/ 783.0 440.0) x))))
(assert
 (= r 1.0))
(assert
 (> x 0.0))
(assert
 (let ((?x43 (* 3.0 x)))
(> 2.0 ?x43)))
(check-sat)
