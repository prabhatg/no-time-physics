; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun g () Real)
(assert
 (= (* (+ x 1.0) p) (- 1.0 y)))
(assert
 (= (* 2.0 y) (- (+ g 1.0) p)))
(assert
 (and (distinct (- 1.0 (* (+ (* 2.0 x) 1.0) p)) g) true))
(check-sat)
