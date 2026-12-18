; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(assert
 (= (+ 1.0 (/ (- 2.0 (* 2.0 x)) 4.0)) 1.0))
(assert
 (let ((?x42 (+ (/ (+ 2.0 (* 2.0 c)) 4.0) (/ (- 2.0 (* 2.0 y)) 4.0))))
 (= ?x42 1.0)))
(assert
 (= y 0.0))
(assert
 (= c 0.0))
(check-sat)
