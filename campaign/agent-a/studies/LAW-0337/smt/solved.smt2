; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun z () Real)
(assert
 (= (+ (* x a) (* y c)) u))
(assert
 (= (+ (* y a) (* z c)) v))
(assert
 (and (distinct (* (- (* x z) (* y y)) (- c a)) (- (* (+ x y) v) (* (+ y z) u))) true))
(check-sat)
