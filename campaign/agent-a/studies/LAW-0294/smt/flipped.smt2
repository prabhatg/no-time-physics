; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun v () Real)
(declare-fun x () Real)
(assert
 (= (/ 17.0 13.0) p))
(assert
 (= q (- (/ 7.0 13.0))))
(assert
 (= v (- (+ p q) 1.0)))
(assert
 (> x 0.0))
(assert
 (let ((?x75 (* x x)))
 (= ?x75 (* (- p 1.0) (- 1.0 q)))))
(assert
 (= (+ (* v v) (* (* 2.0 x) x)) 1.0))
(assert
 (< (- v (* x x)) 0.0))
(check-sat)
