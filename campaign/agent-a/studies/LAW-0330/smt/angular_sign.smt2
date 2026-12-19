; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (< (- 8.0 (* (* (* 32.0 x) y) z)) 0.0))
(check-sat)
