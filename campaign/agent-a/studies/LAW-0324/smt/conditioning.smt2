; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= (* 5.0 x) 4.0))
(assert
 (= (* 6.0 y) 5.0))
(assert
 (and (distinct x y) true))
(assert
 (let ((?x39 (* x y)))
 (= (/ 2.0 3.0) ?x39)))
(assert
 (= (* 5.0 z) 4.0))
(assert
 (= z x))
(check-sat)
