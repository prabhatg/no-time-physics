; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun r () Real)
(declare-fun e () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> d 0.0))
(assert
 (= (* r d) (- (* y b) (* x a))))
(assert
 (let ((?x76 (- 1.0 e)))
 (>= a ?x76)))
(assert
 (<= b (+ 1.0 e)))
(assert
 (let ((?x76 (- 1.0 e)))
 (>= r ?x76)))
(assert
 (< (* e (+ (+ x y) d)) (+ (- d y) x)))
(check-sat)
