; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Int)
(declare-fun y () Int)
(assert
 (= x 3))
(assert
 (= y 4))
(assert
 (or (and (distinct (+ (- x (* 2 y)) 5) 0) true) (and (distinct (- (+ (* 2 x) y) 10) 0) true)))
(check-sat)
