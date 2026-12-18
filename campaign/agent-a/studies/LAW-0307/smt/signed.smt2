; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (let ((?x72 (* 3.0 x)))
 (let ((?x82 (+ 1.0 ?x72)))
 (= ?x82 0.0))))
(assert
 (= (* 3.0 y) 0.0))
(assert
 (let ((?x73 (+ (+ 1.0 (* 2.0 (+ 1.0 (* 3.0 x)))) (+ 1.0 (* 6.0 x)))))
(and (distinct (+ (^ ?x73 2.0) (^ (* 12.0 y) 2.0)) 0.0) true)))
(check-sat)
