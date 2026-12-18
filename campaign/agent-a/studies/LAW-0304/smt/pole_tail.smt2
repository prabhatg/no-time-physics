; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(assert
 (< (- (- x y) a) (- (/ 3.0 125.0))))
(assert
 (= x (+ (+ y a) b)))
(assert
 (>= b 0.0))
(check-sat)
