; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun k () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (> g 0.0))
(assert
 (> k 0.0))
(assert
 (> d 0.0))
(assert
 (> x 0.0))
(assert
 (= (+ (+ (* x x) (* (+ k d) x)) (* g d)) 0.0))
(check-sat)
