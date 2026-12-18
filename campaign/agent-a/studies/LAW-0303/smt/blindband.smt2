; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= z 0.0))
(assert
 (= (* z x) (* z y)))
(check-sat)
