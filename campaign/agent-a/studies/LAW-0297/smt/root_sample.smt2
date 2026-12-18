; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(assert
 (= (/ 7.0 6.0) x))
(assert
 (= b (- (* (* 2.0 (- 1.0 x)) (+ 5.0 x)) (/ 3.0 10.0))))
(assert
 (let ((?x112 (* b b)))
(>= ?x112 (* (* 2.0 (- (* x x) 1.0)) (^ (+ x 2.0) 2.0)))))
(check-sat)
