; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(declare-fun w () Real)
(declare-fun v () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= z 0.0))
(assert
 (= u 1.0))
(assert
 (= w 2.0))
(assert
 (= v 1.0))
(assert
 (= (- (* x y) (* z z)) (- (* u w) (* v v))))
(assert
 (and (distinct (+ (+ x y) (* 2.0 z)) (+ (+ u w) (* 2.0 v))) true))
(check-sat)
