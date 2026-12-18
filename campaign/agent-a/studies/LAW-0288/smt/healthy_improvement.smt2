; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (>= t 0.0))
(assert
 (<= t 12.0))
(assert
 (let ((?x33 (- (+ (/ 1.0 3.0) (/ (* 2.0 (/ t 12.0)) 3.0)) (^ (/ t 12.0) 2.0))))
(< (- 4.0 (* (/ t 4.0) ?x33)) (/ 8.0 3.0))))
(check-sat)
