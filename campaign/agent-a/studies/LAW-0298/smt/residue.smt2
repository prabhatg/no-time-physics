; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (= t 2.0))
(assert
 (let ((?x41 (* x (+ (+ (+ 1.0 (* t t)) (^ t 4.0)) (^ t 6.0)))))
 (= ?x41 1.0)))
(assert
 (= (/ 1.0 4.0) x))
(check-sat)
