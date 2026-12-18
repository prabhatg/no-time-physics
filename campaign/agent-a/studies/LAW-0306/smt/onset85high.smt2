; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= e (/ 17.0 20.0)))
(assert
 (= (* (* 2.0 x) x) 1.0))
(assert
 (> x 0.0))
(assert
 (let ((?x16 (* 2.0 y)))
 (= ?x16 (+ 1.0 x))))
(assert
 (<= (* (* e e) y) (* 4.0 (- 1.0 e))))
(check-sat)
