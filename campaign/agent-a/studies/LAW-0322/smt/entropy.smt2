; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun k () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (>= k 0.0))
(assert
 (<= k 1.0))
(assert
 (= (+ x y) 1.0))
(assert
 (let ((?x1390 (* y y)))
(let ((?x1132 (* x x)))
(let ((?x1500 (+ ?x1132 ?x1390)))
(let ((?x1222 (+ (^ (+ (* k x) (* (- 1.0 k) y)) 2.0) (^ (+ (* k y) (* (- 1.0 k) x)) 2.0))))
(> ?x1222 ?x1500))))))
(check-sat)
