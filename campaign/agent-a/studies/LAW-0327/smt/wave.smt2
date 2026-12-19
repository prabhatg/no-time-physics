; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun a () Real)
(assert
 (= x 0.0))
(assert
 (= y 0.0))
(assert
 (= z 0.0))
(assert
 (= a (- (+ x y) z)))
(assert
 (and (distinct a 0.0) true))
(check-sat)
