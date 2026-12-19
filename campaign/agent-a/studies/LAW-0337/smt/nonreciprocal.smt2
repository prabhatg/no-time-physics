; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun r () Real)
(declare-fun t () Real)
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (= (* y c) 1.0))
(assert
 (= (+ (* 2.0 a) (* z c)) 0.0))
(assert
 (= (* y r) 1.0))
(assert
 (= (+ (* 2.0 t) (* z r)) (- 1.0)))
(assert
 (and (distinct t (- a c)) true))
(check-sat)
