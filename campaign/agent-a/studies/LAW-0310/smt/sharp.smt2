; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x (- 1.0 (/ (* 3.0 p) 2.0))))
(assert
 (= y (/ (+ 1.0 (* 2.0 x)) 3.0)))
(assert
 (and (distinct (- 1.0 (/ (- (* (* 9.0 y) y) 1.0) 8.0)) (- (/ (* 9.0 p) 4.0) (/ (* (* 9.0 p) p) 8.0))) true))
(check-sat)
