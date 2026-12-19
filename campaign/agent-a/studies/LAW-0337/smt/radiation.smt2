; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(assert
 (= (+ (* x a) (* y c)) 1.0))
(assert
 (= (+ (* y a) (* z c)) 0.0))
(assert
 (= (+ (* x r) (* y s)) 1.0))
(assert
 (= (+ (* y r) (* z s)) (- 1.0)))
(assert
 (and (distinct r (- a c)) true))
(check-sat)
