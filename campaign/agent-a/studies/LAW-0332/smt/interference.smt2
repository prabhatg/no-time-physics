; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (= (^ (+ x y) 2.0) 0.0))
(assert
 (let ((?x97 (* y y)))
(let ((?x90 (* x x)))
(let ((?x102 (+ ?x90 ?x97)))
(> ?x102 0.0)))))
(check-sat)
