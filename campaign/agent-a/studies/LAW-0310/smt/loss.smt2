; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= p (/ 1.0 4.0)))
(assert
 (> x 0.0))
(assert
 (let ((?x96 (* x x)))
 (= ?x96 p)))
(assert
 (and (distinct x 1.0) true))
(assert
 (let ((?x169 (* y p)))
 (= ?x169 (/ (* p 9.0) 16.0))))
(assert
 (= y (/ 9.0 16.0)))
(check-sat)
