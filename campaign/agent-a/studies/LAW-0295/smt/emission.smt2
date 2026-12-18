; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (= (/ 161.0 1000.0) a))
(assert
 (= (/ 169.0 1000.0) b))
(assert
 (= (/ 1.0 125.0) y))
(assert
 (let ((?x61 (- (* b (^ (- 1.0 y) 2.0)) (* a (+ (+ 1.0 y) (* y y))))))
(< (/ 1.0 40000.0) (* y ?x61))))
(check-sat)
