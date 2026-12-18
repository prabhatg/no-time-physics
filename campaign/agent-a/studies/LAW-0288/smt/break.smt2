; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun v () Real)
(declare-fun h () Real)
(declare-fun R () Real)
(assert
 (= a (/ 1.0 4.0)))
(assert
 (= b (/ 1.0 12.0)))
(assert
 (= t 12.0))
(assert
 (= v (/ (* a t) 4.0)))
(assert
 (let ((?x73 (- (+ (/ t 3.0) (/ (* (* (* 2.0 b) t) t) 3.0)) (* (* b b) (^ t 3.0)))))
 (= h (- 4.0 (* a ?x73)))))
(assert
 (> h 0.0))
(assert
 (= (* (* 3.0 h) (- R 1.0)) (* (* a t) (^ (+ 1.0 (* b t)) 2.0))))
(assert
 (and (distinct (* (- 3.0 v) R) 3.0) true))
(check-sat)
