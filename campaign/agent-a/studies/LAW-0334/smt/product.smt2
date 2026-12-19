; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun m () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> x 0.0))
(assert
 (> p 0.0))
(assert
 (and (distinct p x) true))
(assert
 (>= m 0.0))
(assert
 (= (* u (+ p m)) p))
(assert
 (= (* v (+ x m)) x))
(assert
 (and (distinct (- (* p v) (* x u)) (* (* (- p x) v) u)) true))
(check-sat)
