; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun w () Real)
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (= z 1.0))
(assert
 (> u 0.0))
(assert
 (> v 0.0))
(assert
 (= w 0.0))
(assert
 (= (+ (+ x (* 3.0 y)) (* 5.0 z)) (+ (+ u (* 3.0 v)) (* 5.0 w))))
(assert
 (= (+ (- x y) z) (+ (- u v) w)))
(assert
 (and (distinct (+ (+ x y) z) (+ (+ u v) w)) true))
(check-sat)
