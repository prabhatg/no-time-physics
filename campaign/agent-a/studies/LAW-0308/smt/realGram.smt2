; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= (+ 1.0 (/ (- 2.0 (* 2.0 x)) 4.0)) 1.0))
(assert
 (= (/ (- y 1.0) 2.0) 0.0))
(assert
 (let ((?x42 (+ (/ (+ 2.0 (* 2.0 c)) 4.0) (/ (- 2.0 (* 2.0 y)) 4.0))))
 (= ?x42 1.0)))
(assert
 (= d (/ (+ 1.0 c) 2.0)))
(assert
 (or (and (distinct x 1.0) true) (and (distinct y 1.0) true) (and (distinct c 1.0) true) (and (distinct d 1.0) true)))
(check-sat)
