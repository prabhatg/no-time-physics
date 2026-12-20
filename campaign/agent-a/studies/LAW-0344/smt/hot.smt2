; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(assert
 (<= (/ 1.0 4.0) (- (* x y) (* z z))))
(assert
 (= s 1.0))
(assert
 (= x y))
(assert
 (> x 1.0))
(assert
 (= z 0.0))
(check-sat)
