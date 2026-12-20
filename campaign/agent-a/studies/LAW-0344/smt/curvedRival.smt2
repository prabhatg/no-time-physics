; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= x 1.0))
(assert
 (= y 4.0))
(assert
 (= z 9.0))
(assert
 (= a 2.0))
(assert
 (= b 3.0))
(assert
 (= d 1.0))
(assert
 (= (* (- x 1.0) (- x 4.0)) 0.0))
(assert
 (= (* (- y 1.0) (- y 4.0)) 0.0))
(assert
 (and (distinct (* (* (- z 1.0) (- z 4.0)) d) 0.0) true))
(check-sat)
