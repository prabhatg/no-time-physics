; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x64 (* 2.0 x)))
 (= ?x64 (+ 1.0 x))))
(assert
 (= (* 3.0 y) (+ (+ 1.0 (* 2.0 x)) y)))
(assert
 (and (distinct (* 2.0 (- y (* x x))) 1.0) true))
(check-sat)
