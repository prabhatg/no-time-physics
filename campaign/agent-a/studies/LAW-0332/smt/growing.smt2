; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (= m 1.0))
(assert
 (= k (- 1.0)))
(assert
 (= a 1.0))
(assert
 (= d 1.0))
(assert
 (> x 0.0))
(assert
 (= (+ (* (+ (* m x) k) (+ x d)) (* a x)) 0.0))
(check-sat)
