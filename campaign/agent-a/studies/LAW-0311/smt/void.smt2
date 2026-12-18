; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun d () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (>= u v))
(assert
 (>= v 0.0))
(assert
 (>= d 1.0))
(assert
 (< (+ (+ (* x u) (* y v)) (* d (- u v))) (+ (* (+ x y) v) (* (+ 1.0 x) (- u v)))))
(check-sat)
