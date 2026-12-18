; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (let ((?x34 (* x x)))
 (= (* (* 2.0 (+ 1.0 x)) (^ (- 1.0 ?x34) 2.0)) ?x34)))
(assert
 (>= (^ (- 1.0 (* x x)) 3.0) (* x (+ 1.0 (* x x)))))
(check-sat)
