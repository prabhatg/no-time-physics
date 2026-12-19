; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (= (+ a c) 1.0))
(assert
 (= c 1.0))
(check-sat)
