; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun a () Real)
(assert
 (< r 1.0))
(assert
 (>= r (- 1.0)))
(assert
 (let ((?x97 (* a a)))
 (= ?x97 1.0)))
(assert
 (= (* (* a a) (+ 1.0 r)) 2.0))
(check-sat)
