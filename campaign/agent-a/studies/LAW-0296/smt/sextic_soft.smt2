; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(assert
 (> y 0.0))
(assert
 (< y 1.0))
(assert
 (let ((?x91 (^ y 4.0)))
(let ((?x29 (* 16.0 (+ (+ (+ (+ 1.0 y) (^ y 2.0)) (^ y 3.0)) ?x91))))
(>= (* y (- ?x29 (^ (- 1.0 y) 4.0))) 80.0))))
(check-sat)
